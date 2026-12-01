#!/usr/bin/env python3
# Chip Station portable Tcl runtime bootstrap for Windows x64.
# Requires Python 3.9+ and zstandard only when installing from MSYS2 archives.
# Usage: python3 bin/tcl_runtime_bootstrap.py status|path|smoke|install
# status and path are read-only; smoke executes a local Tcl expression.
# install downloads only manifest-pinned archives, verifies SHA-256, rejects unsafe paths,
# extracts allowlisted runtime files into a new directory, and never overwrites an existing runtime.
# Outputs are JSON for automation. Exit code 0 means the requested operation succeeded.
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
from pathlib import PurePosixPath
import shutil
import subprocess
import sys
import tarfile
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "evaluation" / "runtime-manifest.json"


# Load and validate the pinned runtime manifest before any download or filesystem write.
def load_manifest():
    data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    if data.get("platform") != "win-x64":
        raise RuntimeError("This bootstrap currently supports only the win-x64 manifest")
    return data


# Resolve the portable runtime directory without searching or modifying the system PATH.
def runtime_dir(manifest):
    return ROOT / manifest["install_subdir"]


# Return the portable interpreter path and verify that every required runtime file exists.
def portable_tclsh(manifest):
    base = runtime_dir(manifest)
    missing = [name for name in manifest["required_files"] if not (base / name).is_file()]
    if missing:
        raise RuntimeError("Portable Tcl runtime is incomplete: " + ", ".join(missing))
    executable = base / manifest["executable"]
    if not executable.is_file():
        raise RuntimeError("Portable tclsh is missing: " + str(executable))
    return executable


# Execute a version and library smoke test with an isolated environment and bounded runtime.
def smoke_test(manifest):
    executable = portable_tclsh(manifest)
    expression = 'puts "TCL_SMOKE_OK patch=[info patchlevel] library=[file exists [file join $tcl_library init.tcl]]"'
    env = os.environ.copy()
    env["PATH"] = str(executable.parent) + os.pathsep + env.get("PATH", "")
    result = subprocess.run(
        [str(executable)],
        input=expression + "\nexit 0\n",
        text=True,
        encoding="utf-8",
        capture_output=True,
        timeout=20,
        env=env,
        check=False,
    )
    ok = result.returncode == 0 and "TCL_SMOKE_OK" in result.stdout and "library=1" in result.stdout
    return {
        "ok": ok,
        "executable": str(executable),
        "returncode": result.returncode,
        "stdout": result.stdout.strip(),
        "stderr": result.stderr.strip(),
    }


# Download through the system curl TLS stack or Python TLS, never disabling certificate verification.
def download_package(package):
    curl = shutil.which("curl")
    if curl:
        result = subprocess.run(
            [
                curl,
                "--silent",
                "--show-error",
                "--fail",
                "--location",
                "--max-time",
                "300",
                "--proto",
                "=https",
                "--tlsv1.2",
                package["url"],
            ],
            capture_output=True,
            timeout=310,
            check=False,
        )
        if result.returncode != 0:
            raise RuntimeError("curl download failed for " + package["name"] + ": " + result.stderr.decode("utf-8", errors="replace").strip())
        payload = result.stdout
    else:
        request = urllib.request.Request(package["url"], headers={"User-Agent": "chip-station-runtime-bootstrap/1.0"})
        with urllib.request.urlopen(request, timeout=90) as response:
            payload = response.read()
    actual = hashlib.sha256(payload).hexdigest()
    if actual != package["sha256"]:
        raise RuntimeError("SHA-256 mismatch for " + package["name"] + ": " + actual)
    return payload


# Select only regular files below explicit package prefixes and reject traversal or link entries.
def selected_member(member, prefixes):
    path = PurePosixPath(member.name)
    if path.is_absolute() or ".." in path.parts or not member.isfile():
        return False
    normalized = str(path)
    return any(normalized == prefix or normalized.startswith(prefix) for prefix in prefixes)


# Stream-extract allowlisted files while preserving package-relative paths below the staging root.
def extract_package(payload, package, staging):
    try:
        import zstandard
    except ImportError as exc:
        raise RuntimeError("Install requires the Python zstandard package") from exc
    extracted = 0
    with zstandard.ZstdDecompressor().stream_reader(io.BytesIO(payload)) as reader:
        with tarfile.open(fileobj=reader, mode="r|") as archive:
            for member in archive:
                if not selected_member(member, package["include_prefixes"]):
                    continue
                relative = PurePosixPath(member.name)
                destination = staging.joinpath(*relative.parts[1:])
                destination.parent.mkdir(parents=True, exist_ok=True)
                source = archive.extractfile(member)
                if source is None:
                    raise RuntimeError("Unreadable archive member: " + member.name)
                with source, destination.open("xb") as target:
                    shutil.copyfileobj(source, target)
                extracted += 1
    if extracted == 0:
        raise RuntimeError("No allowlisted files extracted for " + package["name"])
    return extracted


# Install into a unique staging directory and atomically rename only when the target does not exist.
def install_runtime(manifest):
    target = runtime_dir(manifest)
    if target.exists():
        raise RuntimeError("Runtime target already exists; refusing to overwrite: " + str(target))
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = target.with_name(target.name + ".installing-" + str(os.getpid()))
    staging.mkdir(exist_ok=False)
    counts = {}
    for package in manifest["packages"]:
        payload = download_package(package)
        counts[package["name"]] = extract_package(payload, package, staging)
    staging.rename(target)
    return {"target": str(target), "extracted_files": counts}


# Emit stable JSON so callers can distinguish missing, blocked, failed, and passing local states.
def emit(payload, exit_code=0):
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return exit_code


# Dispatch explicit read-only, smoke, and install actions; no action is selected implicitly.
def main():
    parser = argparse.ArgumentParser(description="Manage the Chip Station pinned portable Tcl runtime")
    parser.add_argument("action", choices=["status", "path", "smoke", "install"])
    args = parser.parse_args()
    try:
        manifest = load_manifest()
        if args.action == "status":
            target = runtime_dir(manifest)
            ready = target.is_dir() and all((target / name).is_file() for name in manifest["required_files"])
            return emit({"status": "ready" if ready else "missing", "runtime_dir": str(target), "manifest": str(MANIFEST_PATH)}, 0 if ready else 2)
        if args.action == "path":
            return emit({"status": "ready", "tclsh": str(portable_tclsh(manifest))})
        if args.action == "install":
            installed = install_runtime(manifest)
            smoke = smoke_test(manifest)
            return emit({"status": "PASS_LOCAL" if smoke["ok"] else "FAIL", "install": installed, "smoke": smoke}, 0 if smoke["ok"] else 1)
        smoke = smoke_test(manifest)
        return emit({"status": "PASS_LOCAL" if smoke["ok"] else "FAIL", "smoke": smoke}, 0 if smoke["ok"] else 1)
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as exc:
        return emit({"status": "FAIL", "error": str(exc)}, 1)


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# Chip Station local script validation CLI with no third-party Python dependency.
# Usage: python3 bin/script_check.py self-test [--output evaluation/results/local-validation.json]
# Usage: python3 bin/script_check.py run --language tcl|python|shell --mode execute|complete [--expect-exit N] [--stdout-contains TEXT] [--eda-required] FILE
# Usage: python3 bin/script_check.py dual --language tcl|python|shell [--expect-exit N] [--stdout-contains TEXT] [--eda-required] ORIGINAL COPY
# execute runs the file; complete checks Tcl completeness, Python compilation, or bash -n only.
# dual compares Python ASTs, Tcl code normalized by tclsh command boundaries, or Shell parse plus behavior.
# Tcl validation uses the pinned portable runtime. EDA-required success remains BLOCKED_EDA.
# All operations are read-only except an explicitly requested JSON output report.
import argparse
import ast
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "evaluation" / "runtime-manifest.json"
FIXTURE_ROOT = ROOT / "evaluation" / "fixtures"
CASES_PATH = FIXTURE_ROOT / "cases.json"
TCL_COMPLETE = r'''set channel [open $env(CHIP_SCRIPT) r]
fconfigure $channel -encoding utf-8
set source [read $channel]
close $channel
set complete [info complete $source]
puts "complete=$complete"
exit [expr {$complete ? 0 : 2}]
'''
TCL_COMPARE = r'''proc normalize_source {source} {
    set normalized ""
    set buffer ""
    set at_command_start 1
    foreach line [split $source "\n"] {
        if {$at_command_start && [regexp {^\s*#} $line]} {
            continue
        }
        append buffer $line "\n"
        append normalized $line "\n"
        if {[info complete $buffer]} {
            set buffer ""
            set at_command_start 1
        } else {
            set at_command_start 0
        }
    }
    return $normalized
}
proc read_source {path} {
    set channel [open $path r]
    fconfigure $channel -encoding utf-8
    set source [read $channel]
    close $channel
    return $source
}
set left [normalize_source [read_source $env(CHIP_LEFT)]]
set right [normalize_source [read_source $env(CHIP_RIGHT)]]
if {$left eq $right} {
    puts "code_equal=1"
    exit 0
}
puts "code_equal=0"
exit 3
'''


# Load the pinned runtime manifest shared with the bootstrap utility.
def load_manifest():
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


# Locate the portable Tcl interpreter and reject incomplete runtime installations.
def tclsh_path():
    manifest = load_manifest()
    base = ROOT / manifest["install_subdir"]
    missing = [name for name in manifest["required_files"] if not (base / name).is_file()]
    if missing:
        raise RuntimeError("Portable Tcl runtime is incomplete: " + ", ".join(missing))
    return base / manifest["executable"]


# Limit captured output so reports remain readable while retaining diagnostic prefixes.
def clipped(text, limit=12000):
    if len(text) <= limit:
        return text
    return text[:limit] + "\n[output truncated]"


# Execute a bounded subprocess without a shell and normalize return code and captured streams.
def run_process(command, timeout=30, input_text=None, extra_env=None):
    env = os.environ.copy()
    if extra_env:
        env.update(extra_env)
    result = subprocess.run(
        [str(item) for item in command],
        input=input_text,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        timeout=timeout,
        env=env,
        check=False,
    )
    return {
        "command": [str(item) for item in command],
        "returncode": result.returncode,
        "stdout": clipped(result.stdout),
        "stderr": clipped(result.stderr),
    }


# Select an interpreter explicitly; Shell validation reports a missing bash instead of substituting cmd.
def interpreter(language):
    if language == "tcl":
        return tclsh_path()
    if language == "python":
        return Path(sys.executable)
    bash = shutil.which("bash")
    if not bash:
        raise RuntimeError("bash is unavailable for Shell validation")
    return Path(bash)


# Check source completeness or compilability without executing user code.
def static_check(language, path, timeout):
    path = Path(path).resolve()
    if language == "python":
        try:
            compile(path.read_text(encoding="utf-8"), str(path), "exec")
            return {"returncode": 0, "stdout": "syntax_ok=1", "stderr": "", "command": ["python-compile", str(path)]}
        except SyntaxError as exc:
            return {"returncode": 2, "stdout": "syntax_ok=0", "stderr": str(exc), "command": ["python-compile", str(path)]}
    if language == "tcl":
        executable = tclsh_path()
        env = {"CHIP_SCRIPT": str(path)}
        return run_process([executable], timeout, TCL_COMPLETE, env)
    return run_process([interpreter("shell"), "-n", path], timeout)


# Run a script with the selected language runtime and no implicit working-directory changes.
def execute_script(language, path, timeout):
    path = Path(path).resolve()
    if not path.is_file():
        raise RuntimeError("Script does not exist: " + str(path))
    return run_process([interpreter(language), path], timeout)


# Evaluate expected exit code and optional stdout content while preserving the actual process result.
def evaluate_result(result, expected_exit, stdout_contains):
    passed = result["returncode"] == expected_exit
    if stdout_contains:
        passed = passed and stdout_contains in result["stdout"]
    return passed


# Validate one file in execute or completeness-only mode.
def run_single(language, path, mode, expected_exit, stdout_contains, timeout, eda_required=False):
    result = static_check(language, path, timeout) if mode == "complete" else execute_script(language, path, timeout)
    passed = evaluate_result(result, expected_exit, stdout_contains)
    status = "PASS_LOCAL" if passed else "FAIL"
    if passed and eda_required:
        status = "BLOCKED_EDA"
    return {
        "status": status,
        "language": language,
        "mode": mode,
        "path": str(Path(path).resolve()),
        "expected_exit": expected_exit,
        "stdout_contains": stdout_contains,
        "result": result,
        "scope": "local_only_eda_not_run" if eda_required else "local_requested_mode_only",
    }


# Compare Python files by parsed AST so comments cannot affect the result and string hashes remain intact.
def compare_python(original, copy):
    left = ast.dump(ast.parse(Path(original).read_text(encoding="utf-8")), include_attributes=False)
    right = ast.dump(ast.parse(Path(copy).read_text(encoding="utf-8")), include_attributes=False)
    return {"equal": left == right, "method": "python_ast", "detail": "AST equality"}


# Compare Tcl through tclsh, removing comments only at complete-command boundaries.
def compare_tcl(original, copy, timeout):
    result = run_process(
        [tclsh_path()],
        timeout,
        TCL_COMPARE,
        {"CHIP_LEFT": str(Path(original).resolve()), "CHIP_RIGHT": str(Path(copy).resolve())},
    )
    return {"equal": result["returncode"] == 0, "method": "tclsh_info_complete_normalization", "detail": result}


# Shell uses parser checks on both files followed by same-input behavior comparison.
def compare_shell(original, copy, timeout):
    left = static_check("shell", original, timeout)
    right = static_check("shell", copy, timeout)
    passed = left["returncode"] == 0 and right["returncode"] == 0
    return {"equal": passed, "method": "bash_parse_and_behavior", "detail": {"original": left, "copy": right}}


# Validate dual files statically and dynamically with identical execution conditions.
def run_dual(language, original, copy, expected_exit, stdout_contains, timeout, eda_required=False):
    if language == "python":
        comparison = compare_python(original, copy)
    elif language == "tcl":
        comparison = compare_tcl(original, copy, timeout)
    else:
        comparison = compare_shell(original, copy, timeout)
    left = run_single(language, original, "execute", expected_exit, stdout_contains, timeout)
    right = run_single(language, copy, "execute", expected_exit, stdout_contains, timeout)
    behavior_equal = left["result"]["returncode"] == right["result"]["returncode"] and left["result"]["stdout"] == right["result"]["stdout"]
    passed = comparison["equal"] and behavior_equal and left["status"] == "PASS_LOCAL" and right["status"] == "PASS_LOCAL"
    status = "PASS_LOCAL" if passed else "FAIL"
    if passed and eda_required:
        status = "BLOCKED_EDA"
    return {
        "status": status,
        "language": language,
        "original": str(Path(original).resolve()),
        "copy": str(Path(copy).resolve()),
        "comparison": comparison,
        "behavior_equal": behavior_equal,
        "original_result": left,
        "copy_result": right,
        "scope": "local_only_eda_not_run" if eda_required else "local_dual_contract_only",
    }


# Execute a version and initialization-library smoke test against the packaged Tcl runtime.
def runtime_smoke(timeout):
    expression = 'puts "RUNTIME_OK patch=[info patchlevel] library=[file exists [file join $tcl_library init.tcl]]"\nexit 0\n'
    result = run_process([tclsh_path()], timeout, expression)
    passed = result["returncode"] == 0 and "RUNTIME_OK" in result["stdout"] and "library=1" in result["stdout"]
    return {"status": "PASS_LOCAL" if passed else "FAIL", "result": result}


# Run all fixed positive and negative fixtures and optionally persist the actual JSON report.
def self_test(output, timeout):
    cases = json.loads(CASES_PATH.read_text(encoding="utf-8"))
    results = [runtime_smoke(timeout)]
    for case in cases["dual_cases"]:
        result = run_dual(
            case["language"],
            FIXTURE_ROOT / case["original"],
            FIXTURE_ROOT / case["copy"],
            case["expected_exit"],
            case["stdout_contains"],
            timeout,
        )
        result["id"] = case["id"]
        results.append(result)
    for case in cases["negative_dual_cases"]:
        result = run_dual(
            case["language"],
            FIXTURE_ROOT / case["original"],
            FIXTURE_ROOT / case["copy"],
            case["expected_exit"],
            case["stdout_contains"],
            timeout,
        )
        detected = result["status"] == "FAIL" and not result["comparison"]["equal"]
        result["negative_case_detected"] = detected
        result["status"] = "PASS_LOCAL" if detected else "FAIL"
        result["id"] = case["id"]
        results.append(result)
    for case in cases["eda_boundary_cases"]:
        result = run_dual(
            case["language"],
            FIXTURE_ROOT / case["original"],
            FIXTURE_ROOT / case["copy"],
            case["expected_exit"],
            case["stdout_contains"],
            timeout,
            True,
        )
        result["id"] = case["id"]
        results.append(result)
    for case in cases["negative_cases"]:
        result = run_single(
            case["language"],
            FIXTURE_ROOT / case["path"],
            case["mode"],
            case["expected_exit"],
            case["stdout_contains"],
            timeout,
        )
        result["id"] = case["id"]
        results.append(result)
    passed = all(item["status"] in {"PASS_LOCAL", "BLOCKED_EDA"} for item in results)
    report = {
        "status": "PASS_LOCAL" if passed else "FAIL",
        "suite": "script_validation_environment_v1",
        "case_count": len(results),
        "results": results,
        "eda_status": "BLOCKED_EDA",
        "eda_note": "No Innovus command, database, warning, error, timing, DRC/LVS, or IR/EM validation is claimed.",
    }
    if output:
        destination = Path(output).resolve()
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        report["output"] = str(destination)
    return report, 0 if passed else 1


# Print stable JSON and return the intended process exit code.
def emit(payload, exit_code):
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return exit_code


# Parse the explicit action and route it without implicit installs, writes, or EDA execution.
def main():
    parser = argparse.ArgumentParser(description="Validate Tcl, Python, and Shell scripts locally")
    subparsers = parser.add_subparsers(dest="action", required=True)
    run_parser = subparsers.add_parser("run")
    run_parser.add_argument("path")
    run_parser.add_argument("--language", choices=["tcl", "python", "shell"], required=True)
    run_parser.add_argument("--mode", choices=["execute", "complete"], default="execute")
    run_parser.add_argument("--expect-exit", type=int, default=0)
    run_parser.add_argument("--stdout-contains", default="")
    run_parser.add_argument("--timeout", type=int, default=30)
    run_parser.add_argument("--eda-required", action="store_true")
    dual_parser = subparsers.add_parser("dual")
    dual_parser.add_argument("original")
    dual_parser.add_argument("copy")
    dual_parser.add_argument("--language", choices=["tcl", "python", "shell"], required=True)
    dual_parser.add_argument("--expect-exit", type=int, default=0)
    dual_parser.add_argument("--stdout-contains", default="")
    dual_parser.add_argument("--timeout", type=int, default=30)
    dual_parser.add_argument("--eda-required", action="store_true")
    self_parser = subparsers.add_parser("self-test")
    self_parser.add_argument("--output")
    self_parser.add_argument("--timeout", type=int, default=30)
    args = parser.parse_args()
    try:
        if args.action == "run":
            result = run_single(args.language, args.path, args.mode, args.expect_exit, args.stdout_contains, args.timeout, args.eda_required)
            return emit(result, 0 if result["status"] in {"PASS_LOCAL", "BLOCKED_EDA"} else 1)
        if args.action == "dual":
            result = run_dual(args.language, args.original, args.copy, args.expect_exit, args.stdout_contains, args.timeout, args.eda_required)
            return emit(result, 0 if result["status"] in {"PASS_LOCAL", "BLOCKED_EDA"} else 1)
        report, code = self_test(args.output, args.timeout)
        return emit(report, code)
    except (OSError, RuntimeError, ValueError, SyntaxError, subprocess.SubprocessError) as exc:
        return emit({"status": "FAIL", "error": str(exc)}, 1)


if __name__ == "__main__":
    sys.exit(main())

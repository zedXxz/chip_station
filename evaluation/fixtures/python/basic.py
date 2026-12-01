#!/usr/bin/env python3
# Basic Python fixture for AST-based dual-copy comparison and deterministic execution.
# The label deliberately contains # to prevent naive comment stripping from passing.


# Return the sum of integer inputs and preserve a hash character inside a string literal.
def calculate(values):
    return sum(values), "a#b"


# Execute the stable fixture contract without external files or third-party packages.
def main():
    total, label = calculate([1, 2, 3])
    print(f"PYTHON_BASIC_OK total={total} label={label}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env bash
# Basic Shell fixture for dual-copy execution with the same fixed input.
# The hash character in label is data and must not be removed by comparison tooling.
set -euo pipefail
values=(1 2 3)
total=0
label='a#b'
for value in "${values[@]}"; do
    total=$((total + value))
done
printf 'SHELL_BASIC_OK total=%s label=%s\n' "$total" "$label"

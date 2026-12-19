#!/usr/bin/env bash
# Build the round-5 Lean proof (H2 part 1: Smith normal forms of all four flattenings) against Mathlib (pinned in lakefile.toml) and print the axiom audit.
# Needs elan (https://github.com/leanprover/elan). The Mathlib cache download is several GB.
set -euo pipefail
cd "$(dirname "$0")"
lake exe cache get
lake build
lake env lean Verify.lean | tee build_output.txt
if grep -q sorryAx build_output.txt; then echo "FAIL: sorry found"; exit 1; fi
echo OK

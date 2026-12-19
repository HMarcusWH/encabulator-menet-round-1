#!/usr/bin/env bash
# Build Menet's GraphLie library (fetched from arXiv:2612.26226v1 and checked against pinned SHA-256 sums) together with
# our characteristic-free extension (AnyCharacteristic.lean) and the H1 proof (CharTwoQuasiCentroid.lean), then print
# the axiom audits. Needs elan; toolchain is Menet's pin, leanprover/lean4:v4.36.0. No Mathlib.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
ANC=$HERE/third_party/menet-2612.26226v1
"$HERE/fetch_menet_anc.sh" "$ANC"
B=$HERE/_build
rm -rf "$B"; cp -r "$ANC/anc/lean" "$B"
cp "$HERE"/GraphLie/*.lean "$B/GraphLie/"
printf 'import GraphLie.AnyCharacteristic\nimport GraphLie.CharTwoQuasiCentroid\n' >> "$B/GraphLie.lean"
cp "$HERE/lake-manifest.json" "$B/"
cd "$B"
lake build
echo "== Menet's audit (GraphLie/Verify.lean)";        lake env lean GraphLie/Verify.lean
echo "== extension audit (GraphLie/VerifyAnyChar.lean)"; lake env lean GraphLie/VerifyAnyChar.lean
echo "== H1 audit (GraphLie/VerifyCharTwo.lean)";        lake env lean GraphLie/VerifyCharTwo.lean
if grep -nE '\bsorry\b|\badmit\b|native_decide|^axiom ' GraphLie/*.lean GraphLie.lean; then echo "escape hatch found"; exit 1; fi
echo "OK"

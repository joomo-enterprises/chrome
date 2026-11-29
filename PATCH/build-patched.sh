#!/bin/sh
# Fetch V8 at the parent of the CVE-2026-85046 fix and apply upstream's commit.
# This is upstream's patch (V8 commit e0562d87), not an OwlMan-authored change.
# See BUILD.md. Building requires depot_tools (gclient, gn, ninja).
#
# Usage: ./build-patched.sh [checkout-dir]
set -eu

PARENT=b74028b55c1625ac0518212b0029eaa1607f6aa2
DIR="$(cd "$(dirname "$0")" && pwd)"
CHECKOUT="${1:-v8}"

if [ ! -d "$CHECKOUT/.git" ]; then
  git clone --filter=blob:none https://chromium.googlesource.com/v8/v8.git "$CHECKOUT"
fi
cd "$CHECKOUT"
git fetch origin "$PARENT" --depth 1 2>/dev/null || true
git checkout -q "$PARENT"
git apply --check "$DIR/v8-cve-2026-85046.patch"
git apply "$DIR/v8-cve-2026-85046.patch"

echo
echo "Patched V8 at $PARENT (parent of e0562d87)."
echo "Verify: grep -n 'all_elements_kinds_equal' src/compiler/js-call-reducer.cc"
echo "Build with depot_tools: gclient sync && tools/dev/gm.py x64.release"
echo "Test:  out/x64.release/d8 --allow-natives-syntax --maglev \\"
echo "         test/mjsunit/regress/regress-crbug-542403045.js"
# CVE-2026-85046 — upstream V8 patch and build recipe

This is **upstream's real fix, not an OwlMan-authored patch**: V8 commit
`e0562d87ad9c17042b581582c99237d798572e67`, authored by Jakob Linke
(jgruber@chromium.org) on 7 August 2026, landed in V8 main and rolled into
Chrome 152.0.7977.82 (3 September 2026).

- Commit (gitiles): https://chromium.googlesource.com/v8/v8/+/e0562d87ad9c17042b581582c99237d798572e67
- Commit (GitHub mirror): https://github.com/v8/v8/commit/e0562d87ad9c17042b581582c99237d798572e67
- Review: https://chromium-review.googlesource.com/c/v8/v8/+/8213162
- Parent commit: `b74028b55c1625ac0518212b0029eaa1607f6aa2`
- Bug: 542403045

## What the commit fixes

`CanInlineArrayIteratingBuiltin` unions the receiver's element kinds, so
polymorphic feedback yields a kind that no single receiver need have:
`{PACKED_SMI, PACKED}` unions to `PACKED_ELEMENTS`. That is fine for the
iterating builtins, which only read the receiver, but the inlined
`Array.prototype.sort` snapshots the elements, runs `comparefn`, and copies
the snapshot back specialised on the union kind.

A `comparefn` can narrow the live receiver to another kind in the map set
(`a.fill(0)` turns `PACKED_ELEMENTS` into `PACKED_SMI_ELEMENTS`). The
post-callback check accepts that map because it is in the original set, and
the copy-back then stores the snapshotted `HeapObject`s into a
Smi-elements array. Smi consumers of the resulting array read those
`HeapObject`s as Smis and move them without write barriers — the type
confusion the CVE describes.

The fix requires all receiver maps to agree on their elements kind before
inlining, in **both** compilers:

- Turbofan: `src/compiler/js-call-reducer.cc` (`CollectIteratingArrayBuiltinFeedback` / `ReduceArraySort`) —
  adds `all_elements_kinds_equal_` and bails out of the reduction when the
  receiver maps disagree.
- Maglev: `src/maglev/maglev-graph-builder.cc` (`TryReduceArrayPrototypeSort`) —
  `FAIL(" to reduce Array.prototype.sort - receiver elements kinds disagree")`.
- Regression test: `test/mjsunit/regress/regress-crbug-542403045.js`.

Monomorphic feedback is unaffected, as is polymorphism whose maps share an
elements kind; sites with mixed kinds fall back to the generic builtin.

This confirms the corpus's inferred mechanism (a comparator mutating the
element kind during an inlined sort) and sharpens it: the check after the
callback accepted the narrowed map because the original map set was a union
of element kinds, not because the check was skipped entirely.

## Files changed

```
 src/compiler/js-call-reducer.cc               | 12 +++
 src/maglev/maglev-graph-builder.cc            | 10 +++
 test/mjsunit/regress/regress-crbug-542403045.js | 89 +++++++++++++++++
 3 files changed, 111 insertions(+)
```

## Apply to the vulnerable V8 revision

```sh
git clone --filter=blob:none https://chromium.googlesource.com/v8/v8.git v8
cd v8
git checkout b74028b55c1625ac0518212b0029eaa1607f6aa2
git apply ../PATCH/v8-cve-2026-85046.patch
```

The patch is the commit as exported by the V8 GitHub mirror, including its
commit header; `git apply` ignores the header and applies the three-file diff.
For a Chromium checkout, apply it inside `v8/` at the Chromium revision whose
`DEPS` pins V8 to `b74028b...` — or simply build the fixed line, Chrome
152.0.7977.82.

## Verification performed

- `git apply --check` on a tree containing the exact parent blobs
  (`b74028b`) — applies clean.
- Applied; both patched source files and the new regression test are
  **byte-identical** to the blobs at the fixed commit (`cmp`). This proves the
  diff in this package is exactly the upstream change, not a reconstruction.
- `git apply --check` on the fixed tree — correctly rejected as already
  applied (and the test file already exists).

**Not verified here: a browser/V8 build.** A V8 or Chromium build needs
depot_tools and a multi-gigabyte checkout; no compile was attempted on this
host. Compilation is attested by the commit having landed in V8 main through
the Chromium commit queue and shipping in Chrome 152.0.7977.82.

## Building and testing the patched V8

With `depot_tools` on PATH:

```sh
fetch v8                       # or the partial clone above
cd v8
gclient sync
tools/dev/gm.py x64.release    # builds d8 and run-tests
out/x64.release/d8 --allow-natives-syntax --maglev \
    test/mjsunit/regress/regress-crbug-542403045.js
```

For Chrome itself, build the fixed line (152.0.7977.82) or apply the patch in
the `v8/` subdirectory of a Chromium checkout at the matching DEPS revision
and use the standard `gn gen out/Release` + `autoninja -C out/Release chrome`
flow.

## Note on the series

Part 7 of the disclosure set documents this commit under "The committed fix".
The corpus's inferred invalidation point (a comparator narrowing the receiver's
element kind during an inlined sort) is confirmed by the commit message: the
post-callback check accepted the narrowed map because the entry map set was a
union of element kinds. The fix is not a patch to the sort builtin itself but a
refusal to inline `Array.prototype.sort` when the receiver maps disagree on
elements kind.
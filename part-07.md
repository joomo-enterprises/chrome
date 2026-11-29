---
title: "The First and Most Fundamental Flaw: CVE-2026-85046"
slug: chrome-part-07-the-first-and-most-fundamental-flaw
topic: endpoints
part: 7
status: draft
---

# Part 7 — The First and Most Fundamental Flaw: CVE-2026-85046

![The first and most fundamental flaw](images/part7-confusion.jpg)

*The advisory sentence is short, and every clause matters: type confusion in
V8, before a specific version, remote attacker, arbitrary code inside the
sandbox, crafted HTML page. This part takes it apart.*

## What the advisory says

> Type confusion in V8 in Google Chrome prior to **152.0.7977.82** allowed a
> remote attacker to execute arbitrary code **inside the sandbox** via a
> crafted HTML page.

The public record adds the details that make it a corpus entry rather than a
line item:

- **CWE-843** — type confusion.
- **CVSS 8.8** — `AV:N/AC:L/PR:N/UI:R/S:U/C:H/I:H/A:H`.
- Published **2026-09-03**; fix commit
  `e0562d87ad9c17042b581582c99237d798572e67`.
- Added to **CISA KEV on 2026-09-04**, remediation deadline **2026-09-18**.
- Affected component: the **Maglev and Turbofan inline implementation of
  `Array.prototype.sort`**.
- **EPSS 1.16%** at the time of the record — early, and expected to climb as
  exploit code circulated.

This was **actively exploited**. That is why a browser bug with a one-click
user-interaction requirement and a sandbox boundary sits in the corpus at all.

## The mechanism

`Array.prototype.sort` sorts with a user-supplied comparator. During the sort,
the engine calls that comparator repeatedly. The comparator can mutate the
array — that is allowed by the specification — including changing its element
kind from small integers to object pointers, or back.

The optimised sort in Maglev and Turbofan:

1. checked the array's element kind at entry;
2. assumed that kind for the duration of the inlined sort;
3. **did not fully re-check after the comparator callback**.

When the comparator mutated the array, the inlined code kept reading elements
according to the entry kind. Two different types were then treated as the same
type. Concretely:

- the fast path believes it is reading an array of small integers;
- the comparator mutates the array so an element is now a heap object pointer
  (or vice versa);
- the inlined code reads the raw 64-bit value according to the old kind;
- a pointer is interpreted as a number, or a number as a pointer.

That yields the two primitives every V8 exploit needs: **addrof** (leak an
object's address as a number) and **fakeobj** (treat a controlled number as a
heap object). From there: arbitrary read/write in the renderer, then code
execution inside the renderer sandbox.

## What is documented, and what is inferred

The corpus is careful about this line, and so is this series:

**Documented:** CWE-843, the CVSS vector, the affected component, the fixed
version and commit, the KEV dates and deadline, the EPSS value at record time,
and exploitation in the wild.

**Inferred, and now confirmed by the public fix:** the specific invalidation
point (the comparator mutating the element kind during the sort) and the
addrof/fakeobj derivation. Both are the canonical shape for this bug class and
are consistent with the component named in the advisory; public research notes
referenced by the corpus describe it as an inline-sort type confusion.

**Unknown:** the exact sandbox-escape chain used in the wild, and whether the
in-the-wild exploit targeted desktop or a mobile platform.

## The committed fix

The upstream fix is V8 commit `e0562d87ad9c17042b581582c99237d798572e67` —
*"[compiler] Don't inline Array.prototype.sort on mixed elements kinds."* It is
not a patch to the sort builtin itself. It requires **all receiver maps at a
call site to agree on their elements kind** before either compiler inlines
sort: Turbofan bails out of the reduction in `js-call-reducer.cc`, and Maglev
fails the reduction in `maglev-graph-builder.cc`. Monomorphic sites, and
polymorphic sites whose maps share an elements kind, keep the fast path; sites
with mixed kinds fall back to the generic builtin.

The commit message also sharpens the mechanism this part describes. The check
after the callback was not absent — it accepted the narrowed map because the
entry map set was a **union of element kinds** (`{PACKED_SMI, PACKED}` unions
to `PACKED_ELEMENTS`). The copy-back was therefore specialised on a kind no
single receiver had to have, and it stored snapshotted heap objects into a
Smi-elements array. Requiring the maps to agree removes the union that made the
post-callback check unsound.

## Why it is the fundamental flaw

Every other weakness in this series is a condition. This one is the defect:
a JIT that made a type assumption across a callback boundary and did not
revalidate it. The version story matters because the fix is a re-check. The
chain matters because the confusion gives a primitive. The remediation matters
because the fix shipped quickly and fleets did not.

A browser is exploited at the seam between code and data. This is that seam.

**Next: Part 8 — patched, exploited, and still behind: the version story, the
KEV clock, and the seven zero-days of 2026.**
---
title: "Patched, Exploited, and Still Behind: The Version Story"
slug: chrome-part-08-patched-exploited-and-still-behind
topic: endpoints
part: 8
status: draft
---

# Part 8 — Patched, Exploited, and Still Behind: The Version Story

![Patched, exploited, and still behind](images/part8-versions.jpg)

*This is the opposite of the FRRouting version story. Here every affected
release has a fixed version, the fix shipped within days, and the only
variable is how long the fleet takes to install it. That variable is the whole
risk.*

## The fixed line

Anything below **152.0.7977.82** is vulnerable. The fix landed on 2026-09-03 in
commit `e0562d87ad9c17042b581582c99237d798572e67` and shipped in the stable
channel. Chrome's release cadence is measured in days-to-weeks, not quarters;
this is one of the reasons the browser is patchable at all.

For the Chromium family, the fix propagates upstream:

- **Edge** takes the Chromium fix and ships it on its own stable schedule.
- **Brave** takes the same fix.
- **Opera** and embedded Chromium products take it when their vendor rebuilds.

None of them are independent fixes. They are the same patch with different
release engineering around it.

## The KEV clock

CISA added the CVE to KEV on **2026-09-04** — one day after publication — with
a remediation deadline of **2026-09-18**. That is a fifteen-day window, and it
is not a suggestion: KEV deadlines are the US federal civilian deadline and a
useful external clock for everyone else.

The clock is the point. The vulnerability was exploited **before** the patch
shipped; KEV existence means the exploit was already in the wild. A defender
who reads "patched" as "safe" has skipped the only question that matters:
patched **where**?

## Fleet lag, measured honestly

Chrome's own update mechanism is fast when it is allowed to be. The lag comes
from the places where it is not:

- **Update policy disabled or unmanaged** — the browser waits for a user who
  never restarts.
- **Pinned versions** for compatibility with an internal application.
- **Extended Stable** — a deliberate slower channel; good for change control,
  bad for zero-day latency.
- **Frozen images and VDI** — the golden image is patched; the running
  instances are not.
- **Contractor and BYOD endpoints** — no policy, no inventory, no EDR.

The corpus's residual-risk section says it plainly: with current Chrome and
EDR, exposure is entirely **fleet lag** — the gap between 2026-09-04 and
whenever the last endpoint updated.

## Seven zero-days in one year

CVE-2026-85046 is not an anomaly. The corpus notes **seven Chrome zero-days
patched across 2026**. That rate is the normal background of a browser that is
68.79% of the market: it is the most attacked user-facing program on earth,
and its bugs are worth the most on the exploit market because a click converts
into code execution on any machine.

A fleet that treats each zero-day as a one-off emergency will spend the year
in emergency mode. A fleet that treats browser patching as a permanent,
measured process — channel, policy, compliance reporting, exception list —
will spend the year at a known latency instead.

## What "patched" should mean operationally

- A version inventory that answers "how many endpoints are below
  152.0.7977.82?" without asking the user.
- An enforced update policy with a maximum allowed staleness (days, not
  months).
- A named exception process for pinned endpoints, with compensating controls.
- A separate answer for Chromium derivatives, because their ship dates differ.

The version check is definitive. That is a gift: unlike most of this corpus,
the detection question here has an exact answer, and it is a string comparison.

**Next: Part 9 — from a click to a shell: the chain, the sandbox line, and
what an attacker does with the sessions already open.**
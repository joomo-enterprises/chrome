---
title: "The Browser That Runs the Network: What Chrome Actually Is"
slug: chrome-part-01-the-browser-that-runs-the-network
topic: endpoints
part: 1
status: draft
---

# Part 1 — The Browser That Runs the Network: What Chrome Actually Is

![The browser that runs the network](images/part1-browser.jpg)

*It is the program every network engineer uses every day, and almost nobody
counts it as infrastructure. Chrome is 68.79% of the browser market — roughly
3.5 billion people — and it runs on the workstations that hold the credentials
to everything else in this corpus. This series walks towards a flaw in the
machinery that makes it work: a type confusion in V8 that was exploited in the
wild before most fleets had updated.*

## The program you stop seeing

A web browser is three engines wearing one window. A **rendering engine**
turns HTML and CSS into pixels. A **JavaScript engine** executes the code that
makes pages behave. A **sandbox** tries to keep whatever the first two do from
touching the rest of the machine.

Chrome's rendering engine is Blink; its JavaScript engine is V8. Both are
Google's, both are open source, and both are embedded in a long list of
products that are not called Chrome.

That is the first thing to understand: Chrome is not one application. It is a
platform that other browsers — Edge, Brave, Opera, and a hundred embedded
browsers — build on. When Chrome has a bad day in V8, the whole Chromium family
has the same bad day.

## The position, in numbers

- **68.79% of the browser market worldwide**, across desktop and mobile.
- About **3.5 billion users**.
- **66.98% on desktop**, which is where the network is operated.

Those numbers are why Chrome appears in a corpus about routers, firewalls and
mail servers at all. The browser is not the thing being defended; it is the
thing the defender is using. A NOC engineer with a Chrome window open has, in
that window, authenticated sessions to routers, hypervisors, cloud consoles,
SSO portals and webmail. The browser is the workstation's most connected
process — and the one process that runs code from strangers by design.

## A reading room with a workshop in the back

The plain analogy: imagine a reading room that accepts any document from
anyone on the street, reads it aloud, and — if the document asks politely —
builds whatever the document describes using the room's tools.

That is a browser. The document is a web page. The reading aloud is rendering;
the building is JavaScript. The room's tools are the machine's memory, CPU and
network. The sandbox is the wall between the reading room and the rest of the
building — a wall that is deliberately thin, because the room has to be useful.

The trade is the same one this corpus keeps meeting: **capability is the
product**. A browser that could not run arbitrary code from arbitrary sites
would not be a browser. The entire security model is built on making that
capability survivable, not on removing it.

## Where this series is going

The flaw at the centre of this series is **CVE-2026-85046**: a type confusion
in V8's optimised implementation of `Array.prototype.sort`, in Chrome before
**152.0.7977.82**. It allowed a remote attacker to execute code inside the
renderer sandbox via a crafted HTML page. It was patched on 2026-09-03, added
to CISA's Known Exploited Vulnerabilities catalogue the next day, and given a
remediation deadline of 2026-09-18.

It is a browser bug, which means the exposure is measured in **fleet lag** —
the distance between the day the fix shipped and the day the last endpoint
installed it. That distance is the actual subject of this series.

## What comes next

Part 2 follows the browser into the places it is actually used: the NOC
workstation, the admin laptop, the cloud console tab — and counts what a
compromise there is worth.

**Next: Part 2 — every admin's second window: where Chrome actually sits, and
why the most important browser in the estate is the one holding router
credentials.**
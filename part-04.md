---
title: "The Price of Being the Default: Chrome vs the Browsers That Chased It"
slug: chrome-part-04-the-price-of-being-the-default
topic: endpoints
part: 4
status: draft
---

# Part 4 — The Price of Being the Default: Chrome vs the Browsers That Chased It

![The price of being the default](images/part4-alternatives.jpg)

*Being the default is a security position, not just a market position. Chrome
is the biggest target because it is the biggest browser, and the Chromium
family inherits its bugs. This part compares the alternatives honestly —
including where each one wins, and which of them are not actually
alternatives at all.*

## The field

**Chrome (Blink + V8).** The default on most platforms, the compatibility
target for the web, and the fastest-shipping browser of the major vendors.
Its security model is mature: Site Isolation, a strong renderer sandbox, and a
rapid release cadence. Its weakness is that the same engine, and therefore the
same bug class, sits under a large share of the market.

**Firefox (Gecko + SpiderMonkey).** The only major browser with an engine that
is not Chromium. That matters: a V8 type confusion does not touch it. Firefox
ships its own sandbox, its own JIT, and its own bug stream. It wins on engine
diversity and on being a genuine alternative when Chromium has a bad quarter.
It loses on compatibility edge cases and on enterprise policy tooling, which
is thinner.

**Safari (WebKit + JavaScriptCore).** Wins on platform integration and on
being the browser Apple ships; loses on being available only on Apple
platforms. In a mixed estate it is a second browser to patch, not a
replacement for Chrome. Its engine is independent, so it is not exposed to
V8 bugs.

**Edge (Chromium + V8).** Wins on enterprise management: policy templates,
update controls, and an **Extended Stable** channel that gives change-averse
fleets a slower, longer-support release line. It loses on independence: it is
Chromium, so a V8 bug is an Edge bug, fixed on the same upstream schedule.

**Brave (Chromium + V8).** Wins on privacy defaults and on blocking a lot of
the malvertising delivery path by default. It loses on the same independence
test: the engine and the JIT are Chromium's, and the fix arrives when Chromium
ships it.

## The honest comparison

If the question is "which browser has the fewest exploitable bugs", the answer
changes monthly and cannot be read from market share. If the question is
"which browser reduces the blast radius of a Chromium zero-day", the answer is
**Firefox or Safari**, because they are not Chromium. If the question is "which
browser can I manage across a mixed estate", the answer is **Chrome or Edge**,
because the tooling exists.

The corpus is blunt about the trade: every Chromium derivative inherits the
fix from upstream, which is good for patch speed and bad for diversity. Edge
and Brave are not mitigations for a V8 bug. They are the same bug with a
different logo.

## Why Chrome still wins

Compatibility is a security feature in the opposite direction: a browser that
breaks the admin console is a browser the admin works around. Chrome's
compatibility and its update plumbing are why it became the default, and both
are real advantages.

The price is the one this corpus keeps naming: **monoculture**. When 68.79% of
the market runs one engine, one bug class reaches most of the internet at once.
The fix also reaches most of the internet at once — if the fleet updates.

## What this means for the CVE

CVE-2026-85046 is a V8 bug. That means:

- Chrome, Edge, Brave, Opera and every embedded Chromium are affected;
- Firefox and Safari are not;
- patching Chromium fixes all the derivatives, but only when each vendor ships
  the upstream fix and each fleet installs it.

The alternative to Chrome is not another Chromium skin. It is a different
engine — or a different architecture, where the browser that holds the keys is
not the browser that reads the open web.

**Next: Part 5 — inside V8: the engine that bets on shapes, and the inline
caches that make JavaScript fast enough to be dangerous.**
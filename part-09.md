---
title: "From a Click to a Shell: The Chain and the Sandbox Line"
slug: chrome-part-09-from-a-click-to-a-shell
topic: endpoints
part: 9
status: draft
---

# Part 9 — From a Click to a Shell: The Chain and the Sandbox Line

![From a click to a shell](images/part9-chain.jpg)

*Six steps separate a link from code execution, and the line between steps 5
and 6 is the sandbox. This part walks the chain the corpus documents, then does
the honest blast-radius math — because for an admin workstation, the chain
does not need to reach step 6 to be an incident.*

## The chain

1. **Victim visits an attacker-controlled page.** Malvertising, a compromised
   legitimate site, or a spear-phishing link. The CVSS vector says **UI:R** —
   the user must load the page, but nothing more. No click on a prompt, no
   file download, no credential entry.
2. **The page runs JavaScript.** It creates an array, installs a comparator
   that mutates element kinds mid-sort, and calls `sort()` enough times to
   trigger JIT optimisation.
3. **The optimised code confuses the element kinds.** This is CVE-2026-85046.
4. **The attacker derives addrof/fakeobj** and builds arbitrary read/write
   inside the renderer.
5. **Code execution inside the renderer sandbox.** The attacker now runs native
   code with the renderer's privileges: DOM access, cookies, same-origin
   requests, the session.
6. **Sandbox escape.** A second bug — typically in IPC, the GPU process, or a
   platform component — converts renderer code execution into OS-level
   execution.

Steps 1–5 are this CVE. Step 6 is the rest of the chain, and KEV status tells
you it existed in the wild.

## The line that matters

The sandbox line is real, and it is why browser bugs are not automatically host
compromises. But step 5 is not a consolation prize.

For an admin workstation with infrastructure sessions open, step 5 is enough
to:

- read the session cookie for the router, firewall or cloud console;
- issue authenticated requests from the browser, with the user's credentials;
- read the DOM of webmail and ticketing tabs;
- exfiltrate tokens and profile data;
- persist in the profile until the sessions are revoked.

That is the corpus's blast-radius argument: per endpoint the impact model says
B=4 — one machine — but *whose machine* changes the aggregate. On a NOC
workstation the browser is a jump host into the management plane of the entire
estate. On a domain admin's laptop it is the directory.

## Detection

- **Version check is definitive.** Below 152.0.7977.82 is vulnerable. This is
  the one control that answers the question exactly.
- **EDR behaviour.** JIT-sprayed code pages, RWX memory, abnormal child
  processes, credential access from the browser profile. Modern EDR catches
  this class well — which is the corpus's C=2.
- **Crash telemetry.** Type confusion often produces renderer crashes before a
  working exploit. A spike in renderer crashes on a small set of hosts is a
  signal.
- **What is silent:** a well-built exploit against a browser two versions
  behind, on a host with no EDR. That is the population that gets compromised.

## The C-mitigation and its blind spot

The purchased control is **EDR** — Bitdefender, CrowdStrike, SentinelOne,
Defender. It detects post-exploitation behaviour: JIT spraying, heap
manipulation, shellcode in anonymous executable memory, credential dumping
from browser profiles, unexpected process trees.

What it cannot do:

- **It does not stop the type confusion.** The browser is executing its own
  broken logic correctly; there is no signature for "the JIT made a wrong
  assumption".
- **It is a detection race.** An attacker who exfiltrates cookies quietly,
  without shellcode, may never trip a behavioural rule.
- **It requires an agent.** An unmanaged contractor laptop or a jump box with
  no agent has no coverage.
- **Network IPS is near-useless.** The payload is HTTP(S) JavaScript, the
  traffic is encrypted, and V8 exploit signatures do not generalise.

**Next: Part 10 — the way out: patch, isolate, and stop browsing as root.**
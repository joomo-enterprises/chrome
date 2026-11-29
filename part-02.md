---
title: "Every Admin's Second Window: Where Chrome Actually Sits"
slug: chrome-part-02-every-admins-second-window
topic: endpoints
part: 2
status: draft
---

# Part 2 — Every Admin's Second Window: Where Chrome Actually Sits

![Every admin's second window](images/part2-workstation.jpg)

*Chrome's market share is a consumer statistic. Its security position is an
infrastructure fact. The browser is the client for every management plane in
this corpus — routers, firewalls, hypervisors, mail consoles, SSO — and it
keeps those sessions warm in background tabs while the engineer does something
else.*

## The workstation is the new perimeter

Twenty years ago, the network was managed from a serial console and a terminal
emulator. Today it is managed from a browser tab. Every major network and
cloud vendor ships a web UI first and a CLI second:

- router and switch dashboards;
- firewall and VPN consoles;
- hypervisor and cloud provider consoles;
- mail and directory administration;
- SSO, identity and ticketing portals;
- monitoring and logging dashboards.

Each of those tabs holds a live authenticated session. Each session is a
credential that the browser stores, refreshes and replays automatically. The
engineer does not re-authenticate for every click; that is the point of the
session, and that is the exposure.

## The browser as jump host

In a well-run estate, the admin workstation is treated as a privileged access
workstation: a dedicated machine that can reach the management plane and
nothing else. In a normally-run estate, it is the same laptop that reads email,
opens vendor documentation, and follows a link from a conference chat.

That laptop is a jump host. A compromise there does not need to break the
firewall; it can use the sessions the engineer already opened. This is why the
blast radius of a browser bug is not "one endpoint" in any meaningful sense.
It is one endpoint with the keys to the estate.

## Three populations, three risk shapes

**The NOC and network engineering fleet.** High-value sessions, high browsing
volume (vendor docs, forums, release notes), often Windows, often with local
admin rights for tooling. The worst combination: privileged sessions and
unrestricted web use on the same machine.

**The general corporate fleet.** Lower per-endpoint value, much larger surface.
This is where browser zero-days usually land first — malvertising and
compromised sites do not target job titles.

**The contractor and unmanaged fleet.** No EDR agent, no forced-update policy,
no asset inventory. This is the population that stays vulnerable longest, and
the one that turns a patched CVE into a recurring incident.

## Why email and chat matter here

The delivery path for a browser exploit is usually not the browser's address
bar. It is a link in email, a link in a chat, a malvertisement on a legitimate
site, or a compromised site that the user visits on purpose. The corpus's
Chrome entry lists exactly these: malvertising, a compromised legitimate site,
a spear-phishing link.

That means mail filtering and user awareness are part of the browser's defence
surface, even though they are not part of the browser. It also means the
question "do we have Chrome patched?" is not answerable by looking at Chrome
alone. The other question is "who can get a link in front of the people who
use it?"

## The operational asymmetry

An attacker needs one successful click on one unpatched browser. A defender
needs every browser on every endpoint patched, every time, within days. That
asymmetry is the reason browser zero-days are permanent background risk rather
than incidents with an end date.

The rest of this series is about the machinery that makes that asymmetry
possible — and about the one architectural control that changes it: getting the
privileged browser off the machine that browses the open web.

**Next: Part 3 — the most privileged unprivileged process: what Chrome is
allowed to do all day, and why the sandbox is a wall with a door in it.**
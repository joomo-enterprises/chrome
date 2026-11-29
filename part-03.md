---
title: "The Most Privileged Unprivileged Process: What Chrome Does All Day"
slug: chrome-part-03-the-most-privileged-unprivileged-process
topic: endpoints
part: 3
status: draft
---

# Part 3 — The Most Privileged Unprivileged Process: What Chrome Does All Day

![The most privileged unprivileged process](images/part3-process.jpg)

*Security people call the renderer "unprivileged" because it is not root. That
word does a lot of work. The renderer executes code chosen by strangers, reads
the DOM of authenticated sessions, and talks to the network — all day, on
purpose. This part maps what the browser is allowed to do, because the CVE's
impact depends on which of those capabilities the confusion reaches.*

## The process model, in one paragraph

Chrome runs the browser as a fleet of processes: a **browser process** that
owns the window, the profile, the network stack and the policy; a **renderer
process** per site (Site Isolation) that parses and executes the page; a
**GPU process**; a **network service**; and utility processes for audio, video
and storage. The renderer is sandboxed: it can draw to a shared buffer and ask
the browser process for privileged operations, but it cannot open files or
sockets directly.

The design is the same containment argument this corpus keeps meeting. Assume
the renderer will be compromised, and make the compromise stay inside it. The
bug in this series is a bug **inside** the renderer. The question the series
has to answer is what "inside" is still worth.

## What the renderer can do without breaking out

- **Run arbitrary JavaScript** from the page, at full native speed.
- **Read and write the DOM** of every document in its site.
- **Read cookies, localStorage, IndexedDB and session tokens** for that site.
- **Make same-origin requests** with the user's credentials attached.
- **Read the clipboard**, in response to user gestures or policy.
- **Use the GPU** through a broker, and draw anything it likes.
- **Consume memory and CPU** until the browser process kills it.

A renderer compromise therefore does not need a sandbox escape to be useful.
It can exfiltrate the session cookie for the router console, then replay it
from anywhere. It can read the admin's email in an open tab. It can issue
authenticated requests to the cloud console. The corpus is precise about this:
steps 1–5 alone are enough to read session cookies, exfiltrate credentials
from the DOM, and issue authenticated requests.

## "Inside the sandbox" is not "harmless"

The advisory phrase "execute arbitrary code inside the sandbox" is accurate
and easy to misread. It means the attacker gets native code execution in the
renderer process, with the renderer's privileges. It does **not** mean they
cannot reach anything valuable.

What it does mean is that OS-level persistence, filesystem access and lateral
movement require a second step: a sandbox escape, usually a bug in the IPC
broker, the GPU process, or a platform-specific component. CISA added this CVE
to KEV, which tells you that in the wild, the second step existed — either a
chained exploit or a platform whose sandbox was weaker than assumed.

## The extension and profile layer

Two more capabilities sit behind the renderer:

**Extensions** run with a broader permission set than a page, including
background pages and, for some, host permissions. A compromised extension is
not this CVE, but it is the same profile.

**The profile** holds cookies, saved passwords, autofill data, session
restoration and history. A renderer that can read the profile's storage for its
site gets the session; a sandbox escape or profile-level bug gets the rest.

## Why the word "unprivileged" survives

The renderer is unprivileged **relative to the operating system**. That is a
real and important boundary, and it is why a browser bug is not automatically
a host compromise. But privilege is relative to the thing you are attacking.
Against the *estate*, the renderer is one of the most privileged processes on
the machine: it holds the sessions, and the sessions hold the network.

**Next: Part 4 — the price of being the default: what the alternatives
actually offer, and where each of them loses.**
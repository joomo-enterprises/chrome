# Google Chrome: The Browser That Runs the Network — OwlMan Disclosure (10 parts)

OwlMan disclosure series on Google Chrome and CVE-2026-85046 (V8 type
confusion in the Maglev/Turbofan inline implementation of
`Array.prototype.sort`; remote code execution inside the sandbox via a crafted
HTML page, CISA KEV), for publication under **endpoints** on owlman.info.

| Part | Title (catchy headline) | File | Image | Other Image (no text) |
|------|-------------------------|------|-------|------------------------|
| 1 | The Browser That Runs the Network: What Chrome Actually Is | `part-01.md` | `images/part1-browser.jpg` | `other_images/part1.jpg` |
| 2 | Every Admin's Second Window: Where Chrome Actually Sits | `part-02.md` | `images/part2-workstation.jpg` | `other_images/part2.jpg` |
| 3 | The Most Privileged Unprivileged Process: What Chrome Does All Day | `part-03.md` | `images/part3-process.jpg` | `other_images/part3.jpg` |
| 4 | The Price of Being the Default: Chrome vs the Browsers That Chased It | `part-04.md` | `images/part4-alternatives.jpg` | `other_images/part4.jpg` |
| 5 | Inside V8: The Engine That Bets on Shapes | `part-05.md` | `images/part5-v8.jpg` | `other_images/part5.jpg` |
| 6 | The Small Failures First: JIT Assumptions and Inline Caches | `part-06.md` | `images/part6-jit.jpg` | `other_images/part6.jpg` |
| 7 | The First and Most Fundamental Flaw: CVE-2026-85046 | `part-07.md` | `images/part7-confusion.jpg` | `other_images/part7.jpg` |
| 8 | Patched, Exploited, and Still Behind: The Version Story | `part-08.md` | `images/part8-versions.jpg` | `other_images/part8.jpg` |
| 9 | From a Click to a Shell: The Chain and the Sandbox Line | `part-09.md` | `images/part9-chain.jpg` | `other_images/part9.jpg` |
| 10 | The Way Out: Patch, Isolate, and Stop Browsing as Root | `part-10.md` | `images/part10-wayout.jpg` | `other_images/part10.jpg` |

## Looming-problem arc

- **Parts 1–3**: what Chrome is (68.79% of the browser market, ~3.5 billion
  users, 66.98% desktop), where it sits (NOC and admin workstations, cloud
  consoles, SSO, webmail), and what it is allowed to do (renderer privileges,
  sessions, cookies, same-origin requests) → the position problem.
- **Parts 4–6**: the alternatives and the monoculture trade (Firefox and
  Safari are independent engines; Edge and Brave are Chromium), V8's
  speculation machinery (maps, element kinds, inline caches), and the small
  failures that precede a confusion (deopt, invalidation, hostile comparator)
  → the mechanism.
- **Parts 7–8**: CVE-2026-85046 — CWE-843, CVSS 8.8, fixed 152.0.7977.82,
  commit e0562d87, KEV 2026-09-04 with a 2026-09-18 deadline, EPSS 1.16%,
  seven Chrome zero-days in 2026 — and the version story where fleet lag is
  the only variable → the exposure problem.
- **Parts 9–10**: the six-step chain from a click to renderer code execution,
  the sandbox line and what step 5 alone is worth against an admin workstation,
  and the way out — patch, force-update, derivatives, privileged access
  workstations, EDR as backstop → the fix.

## Publication notes (CI-Nuke site, topic: endpoints)

- Topic: `endpoints` (📡, `_id 6b05f6dcdb3012c767d50e74`).
- Each part has YAML front-matter with `title`, `slug`, `topic`, `part`,
  `status` — ingest-ready for Mongo `stories`.
- Slugs follow `chrome-part-0N-<short>`; `part-07.md` slug is
  `chrome-part-07-the-first-and-most-fundamental-flaw` (fixed arc pattern).
- Image layout: labeled hero at TOP (absolute URL,
  `/assets/img/chrome/`), unlabeled companion before the closing `Next:`
  line (relative, `alt=""`, `/assets/img/chrome/v1/`).
- Ingest: `build-ingest.py` emits the idempotent mongosh upsert script
  (upsert on slug; `published_at` as BSON Date; two-figure bodytext pattern).

## Suggested hometext (excerpt) per part

| Part | Hometext |
|------|----------|
| 1 | It is the program every network engineer uses every day, and almost nobody counts it as infrastructure. Chrome is 68.79% of the browser market — roughly 3.5 billion people — and it runs on the workstations that hold the credentials to everything else in this corpus. This series walks towards a flaw in the machinery that makes it work: a type confusion in V8 that was exploited in the wild before most fleets had updated. Impact 5.28, rank 21 of 26. |
| 2 | Chrome's market share is a consumer statistic. Its security position is an infrastructure fact. The browser is the client for every management plane in this corpus — routers, firewalls, hypervisors, mail consoles, SSO — and it keeps those sessions warm in background tabs while the engineer does something else. |
| 3 | Security people call the renderer "unprivileged" because it is not root. That word does a lot of work. The renderer executes code chosen by strangers, reads the DOM of authenticated sessions, and talks to the network — all day, on purpose. This part maps what the browser is allowed to do, because the CVE's impact depends on which of those capabilities the confusion reaches. |
| 4 | Being the default is a security position, not just a market position. Chrome is the biggest target because it is the biggest browser, and the Chromium family inherits its bugs. This part compares the alternatives honestly — including where each one wins, and which of them are not actually alternatives at all. |
| 5 | JavaScript is dynamically typed and V8 runs it at near-native speed. The trick is speculation: V8 watches what your objects look like, bets that they will keep looking that way, and generates specialised machine code. The bug in this series is what happens when the bet is wrong in a way the engine did not re-check. |
| 6 | Before a type confusion becomes a CVE, it is a series of small failures: a map that changed, a cache that missed, a deopt that did not happen. This part walks the failure ladder — the ordinary ways a JIT gets assumptions wrong — because the fundamental flaw is one rung above them. |
| 7 | The advisory sentence is short, and every clause matters: type confusion in V8, before a specific version, remote attacker, arbitrary code inside the sandbox, crafted HTML page. This part takes it apart. |
| 8 | This is the opposite of the FRRouting version story. Here every affected release has a fixed version, the fix shipped within days, and the only variable is how long the fleet takes to install it. That variable is the whole risk. |
| 9 | Six steps separate a link from code execution, and the line between steps 5 and 6 is the sandbox. This part walks the chain the corpus documents, then does the honest blast-radius math — because for an admin workstation, the chain does not need to reach step 6 to be an incident. |
| 10 | The remediation ladder for a browser zero-day is short, and only its top rung is architectural. This part walks the table the corpus gives, prices each rung, and ends where every honest disclosure in this corpus ends: with the fix that actually works, and the residual risk that remains. |

## Patch artefact (upstream V8 commit, verified 2026-11-30)

- `PATCH/v8-cve-2026-85046.patch` — the real upstream fix: V8 commit
  `e0562d87ad9c17042b581582c99237d798572e67`, "Don't inline
  Array.prototype.sort on mixed elements kinds" (Jakob Linke, 7 Aug 2026).
  Two compiler files plus a regression test, 111 insertions; it refuses the
  Turbofan and Maglev inline sort when receiver maps disagree on elements kind.
  Part 7 (`part-07.md`) documents the committed fix in the series body.
- `PATCH/BUILD.md` — provenance (gitiles/GitHub/Chromium review links, parent
  `b74028b`), the mechanism the commit documents, apply/build instructions,
  and the verification record.
- `PATCH/SHA256SUMS` — patch hash, fixed-blob hashes, parent/fix SHAs.
- `PATCH/build-patched.sh` — fetch V8 at the parent revision, apply, build
  recipe.
- Verified: applies clean to the exact parent `b74028b`; the patched files and
  the new regression test are byte-identical to the blobs at the fixed commit;
  correctly rejected on the fixed tree. No local V8/Chromium build was
  attempted (toolchain/size); compilation is attested by the commit landing in
  V8 main and shipping in Chrome 152.0.7977.82.

## GitHub + download (2026-11-30, live)

- Repo: **github.com/joomo-enterprises/chrome** (public) — this whole folder
  (10 parts, README, images/, other_images/, build scripts, PATCH/).
- Release: **v1.1.1** — `chrome-cve-2026-85046-docs-and-patch.zip`
  (README + all 10 parts + `PATCH/`, including the upstream fix; part 7 now
  documents the committed V8 fix). The docs-only **v1.0.0** and the first
  patch release **v1.1.0** remain for history.
- Published on owlman.info under `endpoints`
  (`_id 6b05f6dcdb3012c767d50e74`): all 10 articles live at
  `https://owlman.info/article/endpoints/chrome-part-0N-*`
  (verified 200, two figures each, images 200, sitemap carries all 10).
- Download module: dir_item `chrome-cve-2026-85046-documentation-set`
  (kind download, `topic_slug: endpoints`, `series: chrome-part-`) shows at
  the foot of every published Chrome article — blurb + one Continue →
  `/downloads/item/6b0c88486766d45fa69163d1` (v1.1.0).

## Source corpus

- `/mnt/d/k/internetworking/c2-c3-bugs/08-google-chrome-cve-2026-85046.md`
  (impact 5.28, rank 21 of 26, C=2, uncovered 1.76, SEC — PATCHED, CISA KEV)
- `topics-mapping.md` (endpoints topic assignment, row 21)

_Internal author archive. Article bodies must not contain /mnt paths._
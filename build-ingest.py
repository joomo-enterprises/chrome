#!/usr/bin/env python3
"""Build the mongosh ingest payload for the 10-part Chrome disclosure."""
import json
import re
import os

import markdown

SRC = "/mnt/d/k/internetworking/owlman/Chrome"
PRODUCT = "chrome"
TOPIC_ID = "6b05f6dcdb3012c767d50e74"   # endpoints
USER_ID = "20662f7bd5163d58b8a8cc15"

FIG1 = ('<figure class="article-fig" style="margin-top:1rem">'
        '<img src="https://owlman.info/assets/img/%s/%s" alt=""></figure>')
FIG2 = ('<figure class="article-fig">'
        '<img src="/assets/img/%s/v1/%s" alt="" loading="lazy"></figure>')

HERO = {
    1: "part1-browser.jpg",
    2: "part2-workstation.jpg",
    3: "part3-process.jpg",
    4: "part4-alternatives.jpg",
    5: "part5-v8.jpg",
    6: "part6-jit.jpg",
    7: "part7-confusion.jpg",
    8: "part8-versions.jpg",
    9: "part9-chain.jpg",
    10: "part10-wayout.jpg",
}


def build_story(part_no: int) -> dict:
    path = os.path.join(SRC, f"part-{part_no:02d}.md")
    with open(path, encoding="utf-8") as fh:
        text = fh.read()

    fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    meta = dict(re.findall(r'^(\w+):\s*"?(.*?)"?\s*$', fm.group(1), re.M))
    body = text[fm.end():]

    body = re.sub(r"^# .*$\n", "", body, count=1, flags=re.M)
    body = re.sub(r"!\[[^\]]*\]\(images/[^)]+\)\n?", "", body, count=1)

    html = markdown.markdown(body, extensions=["tables", "fenced_code", "sane_lists", "nl2br"])

    fig1 = FIG1 % (PRODUCT, HERO[part_no])
    fig2 = FIG2 % (PRODUCT, f"part{part_no}.jpg")
    mnext = re.search(r"<p><strong>Next:", html)
    if mnext:
        html = html[:mnext.start()] + fig2 + "\n" + html[mnext.start():]
    else:
        html = html + "\n" + fig2

    bodytext = (fig1 + "\n" + html).strip()
    hometext = " ".join(HOMETEXT[part_no].split())

    print(f"part-{part_no:02d}: slug={meta['slug']} hero={HERO[part_no]} bodychars={len(bodytext)}")

    return {
        "title": meta["title"],
        "slug": meta["slug"],
        "hometext": hometext,
        "bodytext": bodytext,
        "status": "published",
        "comments_enabled": 1,
        "counter": 0,
        "rating_sum": 0,
        "rating_count": 0,
        "language": "en",
        "category_id": 413,
        "legacy_id": None,
        "author_name": "Site Admin",
    }


HOMETEXT = {
    1: "It is the program every network engineer uses every day, and almost nobody counts it as infrastructure. Chrome is 68.79% of the browser market — roughly 3.5 billion people — and it runs on the workstations that hold the credentials to everything else in this corpus. This series walks towards a flaw in the machinery that makes it work: a type confusion in V8 that was exploited in the wild before most fleets had updated. Impact 5.28, rank 21 of 26.",
    2: "Chrome's market share is a consumer statistic. Its security position is an infrastructure fact. The browser is the client for every management plane in this corpus — routers, firewalls, hypervisors, mail consoles, SSO — and it keeps those sessions warm in background tabs while the engineer does something else.",
    3: "Security people call the renderer 'unprivileged' because it is not root. That word does a lot of work. The renderer executes code chosen by strangers, reads the DOM of authenticated sessions, and talks to the network — all day, on purpose. This part maps what the browser is allowed to do, because the CVE's impact depends on which of those capabilities the confusion reaches.",
    4: "Being the default is a security position, not just a market position. Chrome is the biggest target because it is the biggest browser, and the Chromium family inherits its bugs. This part compares the alternatives honestly — including where each one wins, and which of them are not actually alternatives at all.",
    5: "JavaScript is dynamically typed and V8 runs it at near-native speed. The trick is speculation: V8 watches what your objects look like, bets that they will keep looking that way, and generates specialised machine code. The bug in this series is what happens when the bet is wrong in a way the engine did not re-check.",
    6: "Before a type confusion becomes a CVE, it is a series of small failures: a map that changed, a cache that missed, a deopt that did not happen. This part walks the failure ladder — the ordinary ways a JIT gets assumptions wrong — because the fundamental flaw is one rung above them.",
    7: "The advisory sentence is short, and every clause matters: type confusion in V8, before a specific version, remote attacker, arbitrary code inside the sandbox, crafted HTML page. This part takes it apart.",
    8: "This is the opposite of the FRRouting version story. Here every affected release has a fixed version, the fix shipped within days, and the only variable is how long the fleet takes to install it. That variable is the whole risk.",
    9: "Six steps separate a link from code execution, and the line between steps 5 and 6 is the sandbox. This part walks the chain the corpus documents, then does the honest blast-radius math — because for an admin workstation, the chain does not need to reach step 6 to be an incident.",
    10: "The remediation ladder for a browser zero-day is short, and only its top rung is architectural. This part walks the table the corpus gives, prices each rung, and ends where every honest disclosure in this corpus ends: with the fix that actually works, and the residual risk that remains.",
}


stories = [build_story(n) for n in range(1, 11)]

js = """const now = new Date();
const topic = ObjectId("%s");
const user = ObjectId("%s");
const stories = %s;
let inserted = 0, updated = 0;
for (const s of stories) {
  s.topic_id = topic; s.user_id = user; delete s._id;
  s.published_at = new Date(now); s.created_at = new Date(); s.updated_at = new Date();
  const r = db.stories.updateOne({slug: s.slug}, {$set: s}, {upsert: true});
  if (r.upsertedCount) inserted++; else if (r.modifiedCount) updated++;
}
print("inserted=" + inserted + " modified=" + updated);
""" % (TOPIC_ID, USER_ID, json.dumps(stories, indent=1))

with open("/home/sardius/.hermes/cache/scratch/chrome-ingest.js", "w", encoding="utf-8") as fh:
    fh.write(js)
print("Wrote /home/sardius/.hermes/cache/scratch/chrome-ingest.js (", len(js), "bytes )")
"""Recomputes every number in expected.md for lost-backlink-review from input/.

Standard library only. Run from the repository root:
    python tests/lost-backlink-review/expected.py
The rules are the ones in skills/lost-backlink-review/SKILL.md, Step 3 and Step 4.
"""
import csv
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "shiftnest.example"
GENERIC = {"here", "click here", "learn more", "read more", "website", "this site", "this template", "this guide"}
ACTION = {
    "Crawl error": "recheck in 7 days before acting; often temporary",
    "Link removed": "ask the editor to restore the link",
    "Page not found (404)": "find where the article moved; ask for the link on the new page",
    "Redirected": "open the new page and check whether it still links",
    "Noindex": "no action: the page was taken out of search",
    "Not canonical": "check the canonical version of the page; ask there only if it lacks the link",
}


def norm(d):
    d = d.strip().lower()
    return d[4:] if d.startswith("www.") else d


def load(name):
    return list(csv.DictReader(open(os.path.join(HERE, "input", name), encoding="utf-8")))


def main():
    lost = load("lost-backlinks.csv")
    live = load("backlinks.csv")
    pages = load("top-pages.csv")
    still = defaultdict(set)
    for r in live:
        still[norm(r["Referring domain"])].add(r["Target URL"].replace("https://", ""))
    print(f"lost links: {len(lost)}, from {lost and min(r['Lost date'] for r in lost)} to "
          f"{max(r['Lost date'] for r in lost)}")
    rows = []
    for r in lost:
        d, dr, tr = norm(r["Referring domain"]), int(r["Domain rating"]), int(r["Domain traffic"])
        follow = r["Link type"] == "dofollow"
        reason = r["Lost reason"]
        if (dr < 15 and tr < 200) or (not follow and r["Anchor"].strip().lower() in GENERIC):
            pr = "ignore"
        elif reason == "Noindex" or not follow:
            pr = "low"
        elif dr >= 40 and tr >= 5000:
            pr = "high"
        elif dr >= 25:
            pr = "medium"
        else:
            pr = "low"
        if reason == "Crawl error" and pr != "ignore":
            pr = "recheck first (" + pr + " if real)"
        dom_still = d in still
        rows.append((pr, d, dr, tr, "dofollow" if follow else "nofollow", reason, r["Target URL"].replace("https://", ""),
                     r["Lost date"], dom_still, sorted(still.get(d, []))))
    order = {"high": 0, "medium": 1, "low": 3, "ignore": 4}
    rows.sort(key=lambda x: (order.get(x[0].split(" ")[0], 2) if not x[0].startswith("recheck") else 2, -x[2]))
    for x in rows:
        extra = f"; domain still links to {', '.join(x[9])}" if x[8] else ""
        print(f"  [{x[0]}] {x[1]} DR {x[2]}, traffic {x[3]}, {x[4]}, {x[5]}, to {x[6]}, lost {x[7]}{extra}")
    counts = defaultdict(int)
    for x in rows:
        counts[x[0].split(" (")[0]] += 1
    print("by priority:", dict(counts))
    print("domains that still link through another page:", sum(1 for x in rows if x[8]))

    print("\nyour linked pages with a missing or unsuitable target:")
    ok = {p["URL"].replace("https://", ""): p for p in pages if p["HTTP code"] == "200"}
    total_rd = total_df = 0
    for p in pages:
        if p["HTTP code"] == "200" or int(p["Referring domains"]) == 0:
            continue
        url = p["URL"].replace("https://", "")
        slug = url.rstrip("/").split("/")[-1]
        cands = [u for u in ok if u != SITE + "/" and (u.split("/")[-1] in slug or slug.startswith(u.split("/")[-1]))]
        target = cands[0] if cands else "(ask the user)"
        note = ""
        if p["HTTP code"] == "301":
            note = f" (now redirects to {p['Redirect URL'].replace('https://', '')})"
        total_rd += int(p["Referring domains"])
        total_df += int(p["Dofollow referring domains"])
        linkers = sorted({norm(r["Referring domain"]) for r in live if r["Target URL"] == p["URL"]})
        print(f"  {url}: HTTP {p['HTTP code']}{note}, {p['Referring domains']} referring domains "
              f"({p['Dofollow referring domains']} dofollow) -> 301 to {target} "
              f"({ok[target]['Organic clicks last 28 days'] if target in ok else '?'} clicks); linkers: {', '.join(linkers)}")
    print(f"referring domains on broken or badly redirected pages: {total_rd} ({total_df} dofollow)")


if __name__ == "__main__":
    main()

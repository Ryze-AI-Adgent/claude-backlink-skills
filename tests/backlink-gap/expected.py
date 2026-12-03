"""Recomputes every number in expected.md for backlink-gap from input/.

Standard library only. Run from the repository root:
    python tests/backlink-gap/expected.py
The rules are the ones in skills/backlink-gap/SKILL.md, Step 3 and Step 4.
"""
import csv
import os
import re
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "shiftnest.example"
COMPETITORS = ["rotaly.example", "crewclock.example", "staffgrid.example"]
NICHE = {"restaurant management", "hospitality", "hospitality technology", "hr software", "payroll",
         "scheduling software", "workforce wellbeing"}
NEAR = {"small business", "software reviews", "retail operations", "employment law"}
SPAM_WORDS = ["casino", "loan", "loans", "pills", "betting", "link exchange", "adult"]


def norm(d):
    d = d.strip().lower()
    return d[4:] if d.startswith("www.") else d


def main():
    pages = list(csv.DictReader(open(os.path.join(HERE, "input", "page-referring-domains.csv"), encoding="utf-8")))
    own = [p for p in pages if SITE in p["Page URL"]][0]
    comp = [p for p in pages if SITE not in p["Page URL"]]
    yours = int(own["Dofollow referring domains"])
    cm = median(int(p["Dofollow referring domains"]) for p in comp)
    ratio = cm / yours
    print(f"your page: position {own['Position']}, {own['Referring domains']} referring domains, {yours} dofollow, "
          f"{own['Words']} words")
    for p in comp:
        print(f"  {p['Page URL']}: position {p['Position']}, RD {p['Referring domains']}, dofollow "
              f"{p['Dofollow referring domains']}, words {p['Words']}")
    print(f"competitor median dofollow RD: {cm}; ratio {ratio:.2f}")
    verdict = "authority gap" if ratio >= 2 else ("mixed" if ratio >= 1.25 else "not a link gap")
    print(f"verdict: {verdict}; dofollow domains to gain to reach the median: {cm - yours}")
    wm = median(int(p["Words"]) for p in comp)
    print(f"competitor median words {wm}; yours {own['Words']} = {int(own['Words']) / wm:.0%} of median")

    bl = list(csv.DictReader(open(os.path.join(HERE, "input", "backlinks.csv"), encoding="utf-8")))
    linking = {}
    for r in bl:
        linking.setdefault(norm(r["Referring domain"]), set()).add(r["Target URL"])
    rows = list(csv.DictReader(open(os.path.join(HERE, "input", "link-intersect.csv"), encoding="utf-8")))
    cols = [c for c in rows[0].keys() if c.endswith(".example")]
    print(f"\nintersect rows: {len(rows)}")
    out, excluded = [], []
    for r in rows:
        d = norm(r["Domain"])
        dr, tr, topic = int(r["Domain rating"]), int(r["Domain traffic"]), r["Site topic"].strip().lower()
        n_comp = sum(1 for c in cols if norm(c) in COMPETITORS and int(r[c]) > 0)
        if d == SITE or d in COMPETITORS:
            excluded.append((d, "your site or a competitor"))
            continue
        if int(r[SITE]) > 0:
            excluded.append((d, "already links to you"))
            continue
        if d in linking:
            excluded.append((d, "links to you per your backlink export, to " + ", ".join(sorted(linking[d]))))
            continue
        if any(re.search(r"(?<![a-z])" + w, topic + " " + d) for w in SPAM_WORDS) or (dr < 10 and tr < 100):
            excluded.append((d, "spam signal"))
            continue
        if topic not in NICHE and topic not in NEAR:
            excluded.append((d, f"off-topic ({topic})"))
            continue
        if n_comp >= 3 and dr >= 50:
            pr = "1 highest"
        elif n_comp >= 2 and dr >= 30:
            pr = "2 high"
        elif n_comp == 1 and dr >= 50:
            pr = "3 medium"
        else:
            pr = "4 lower"
        out.append((pr, -n_comp, -dr, d, dr, tr, topic, n_comp, "niche" if topic in NICHE else "near"))
    out.sort(key=lambda row: (row[0], row[1], row[8] != "niche", row[2], row[3]))
    for o in out:
        print(f"  [{o[0]}] {o[3]}: DR {o[4]}, traffic {o[5]}, {o[6]} ({o[8]}), links to {o[7]} of 3 competitors")
    print(f"prospects: {len(out)}; by priority:",
          {p: sum(1 for o in out if o[0] == p) for p in ("1 highest", "2 high", "3 medium", "4 lower")})
    print(f"excluded: {len(excluded)}")
    for d, why in excluded:
        print(f"  {d}: {why}")


if __name__ == "__main__":
    main()

"""Recomputes every verdict in expected.md for link-prospect-list from input/prospects.csv.

Standard library only. Run from the repository root:
    python tests/link-prospect-list/expected.py
The rules are the ones in skills/link-prospect-list/SKILL.md, Step 3 and Step 4.
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NICHE = {"restaurant management", "hospitality", "hospitality technology", "hr software", "payroll",
         "restaurant technology", "workforce wellbeing"}
NEAR = {"small business", "employment law", "software reviews", "retail operations"}
GENERIC_CONTACTS = {"", "editorial team", "sales@", "info@", "contact form"}
TACTIC = {  # (tactic, effort tier)
    "mention": ("unlinked mention: ask for the link", 1),
    "partner page": ("partner page listing", 1),
    "broken-own": ("their link points to a broken page of yours: fix with a redirect, then ask to update", 1),
    "best-of list": ("ask to be reviewed for the list", 2),
    "resource page": ("resource page: suggest your template or guide", 2),
    "broken link": ("broken link replacement: offer your page instead of the dead one", 2),
    "guest article": ("guest article for an editorial site", 3),
}


def main():
    rows = list(csv.DictReader(open(os.path.join(HERE, "input", "prospects.csv"), encoding="utf-8")))
    keep, reject = [], []
    for r in rows:
        d = r["Domain"].strip().lower()
        topic = r["Site topic"].strip().lower()
        traffic = int(r["Domain traffic"])
        spam = r["Outbound links to casino, loans or pills"].strip().lower() == "yes"
        wfu = r["Write for us page"].strip().lower() == "yes"
        why = []
        if spam:
            why.append("links out to casino, loans or pills")
        if topic not in NICHE and topic not in NEAR:
            why.append(f"off-topic ({topic})")
        if traffic < 500:
            why.append(f"traffic {traffic} < 500 a month")
        if wfu and r["Page type"] == "guest article" and topic == "general":
            why.append("'write for us' on any topic")
        if why:
            reject.append((d, why))
            continue
        ptype = r["Page type"]
        if r["Mentions brand"] == "yes" and r["Links to you"] == "no":
            key = "mention"
        elif ptype == "broken link" and r["Links to you"] == "yes":
            key = "broken-own"
        else:
            key = ptype
        tactic, tier = TACTIC[key]
        contact = r["Contact"].strip()
        named = contact.lower() not in GENERIC_CONTACTS and not contact.endswith("@")
        ai = r["Cited by AI for target prompt"] == "yes"
        keep.append((tier, 0 if ai else 1, -int(r["Competitors linked"]), -int(r["Domain rating"]), d, tactic,
                     contact if named else "no named person: find the page owner first", ai, r["Page URL"],
                     "niche" if topic in NICHE else "near"))
    keep.sort()
    for k in keep:
        print(f"  tier {k[0]} | {k[4]} | {k[5]} | DR {-k[3]} | competitors {-k[2]} | AI cited {'yes' if k[7] else 'no'}"
              f" | contact: {k[6]} | {k[9]}")
    print(f"qualified: {len(keep)}; by tier:", {t: sum(1 for k in keep if k[0] == t) for t in (1, 2, 3)})
    print(f"named contact missing: {sum(1 for k in keep if k[6].startswith('no named'))}")
    print(f"rejected: {len(reject)}")
    for d, why in reject:
        print(f"  {d}: {'; '.join(why)}")


if __name__ == "__main__":
    main()

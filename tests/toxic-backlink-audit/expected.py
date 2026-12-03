"""Recomputes every number in expected.md for toxic-backlink-audit from input/backlinks.csv.

Standard library only. Run from the repository root:
    python tests/toxic-backlink-audit/expected.py
The rules are the ones in skills/toxic-backlink-audit/SKILL.md, Step 3 and Step 4.
"""
import csv
import os
import re
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = "shiftnest"
SITE = "shiftnest.example"
MONEY = {"restaurant scheduling software", "staff scheduling software", "employee scheduling app",
         "shift scheduling app", "time clock app"}
SPAM_WORDS = ["casino", "betting", "loan", "loans", "pills", "viagra", "crypto", "adult", "porn", "essay"]
GENERIC = {"here", "click here", "learn more", "read more", "website", "this site", "this template", "this guide",
           "link", "more"}
SOLD_WORDS = ["write for us", "write-for-us", "sponsored", "guest post", "guest-post", "network"]


def norm_domain(d):
    d = d.strip().lower()
    return d[4:] if d.startswith("www.") else d


def has_word(text, w):
    return re.search(r"(?<![a-z0-9])" + re.escape(w) + r"(?![a-z0-9])", text.lower()) is not None


def anchor_class(a):
    al = a.strip().lower()
    if any(has_word(al, w) for w in SPAM_WORDS):
        return "off-topic"
    if "http" in al or ".example" in al or al.startswith("www."):
        return "url"
    if al in MONEY:
        return "exact"
    if BRAND in al:
        return "brand"
    if al in GENERIC:
        return "generic"
    return "descriptive"


def main():
    rows = list(csv.DictReader(open(os.path.join(HERE, "input", "backlinks.csv"), encoding="utf-8")))
    links = len(rows)
    dom = defaultdict(list)
    for r in rows:
        dom[norm_domain(r["Referring domain"])].append(r)
    n_dom = len(dom)
    print(f"links: {links}, referring domains: {n_dom}")

    # dofollow by domain: at least one dofollow link
    dofollow = [d for d, rs in dom.items() if any(r["Link type"] == "dofollow" for r in rs)]
    print(f"dofollow domains: {len(dofollow)} of {n_dom} = {len(dofollow) / n_dom:.1%}")
    dl = sum(1 for r in rows if r["Link type"] == "dofollow")
    print(f"dofollow links: {dl} of {links} = {dl / links:.1%}")

    # anchors by domain (most common anchor of the domain) and by link
    by_dom = Counter()
    for d, rs in dom.items():
        a = Counter(r["Anchor"] for r in rs).most_common(1)[0][0]
        by_dom[anchor_class(a)] += 1
    by_link = Counter(anchor_class(r["Anchor"]) for r in rows)
    print("anchor mix by domain:", {k: f"{v} ({v / n_dom:.1%})" for k, v in by_dom.most_common()})
    print("anchor mix by link:", {k: f"{v} ({v / links:.1%})" for k, v in by_link.most_common()})

    # signals per domain
    result = {}
    for d, rs in sorted(dom.items()):
        sig = []
        text = " ".join([d] + [r["Referring page title"] for r in rs] + [r["Anchor"] for r in rs]).lower()
        if any(has_word(text, w) for w in SPAM_WORDS):
            sig.append("T1 spam topic")
        ext = max(int(r["External links on page"]) for r in rs)
        traffic = int(rs[0]["Domain traffic"])
        if ext >= 500 or (ext >= 150 and traffic < 100):
            sig.append("T2 link farm page")
        if traffic < 100:
            sig.append("T3 no real traffic")
        if traffic < 1000 and any(r["Anchor"].strip().lower() in MONEY for r in rs):
            sig.append("T4 exact-match anchor from a weak site")
        pages_by_anchor = defaultdict(set)
        for row in rs:
            anchor = row["Anchor"].strip().lower()
            if anchor:
                pages_by_anchor[anchor].add(row["Referring page URL"])
        if any(len(pages) >= 10 for pages in pages_by_anchor.values()):
            sig.append("T5 repeated across 10+ pages")
        titles = " ".join(r["Referring page title"] + " " + r["Referring page URL"] for r in rs).lower()
        if any(w in titles for w in SOLD_WORDS):
            sig.append("T6 sold placement named on the page")
        follow = any(r["Link type"] == "dofollow" for r in rs)
        if not follow:
            verdict = "no action"
        elif "T1 spam topic" in sig or len(sig) >= 2:
            verdict = "toxic"
        elif len(sig) == 1:
            verdict = "review"
        else:
            verdict = "fine"
        result[d] = (verdict, sig, len(rs), int(rs[0]["Domain rating"]), traffic, ext,
                     min(r["First seen"] for r in rs), Counter(r["Anchor"] for r in rs).most_common(1)[0][0])

    toxic = {d: v for d, v in result.items() if v[0] == "toxic"}
    review = {d: v for d, v in result.items() if v[0] == "review"}
    print(f"\ntoxic domains: {len(toxic)} of {n_dom} = {len(toxic) / n_dom:.1%}")
    tl = sum(v[2] for v in toxic.values())
    print(f"links from toxic domains: {tl} of {links} = {tl / links:.1%}")
    print(f"review domains: {len(review)}")
    built = {d: v for d, v in toxic.items() if any(s[:2] in ("T4", "T5", "T6") for s in v[1])}
    spam = {d: v for d, v in toxic.items() if d not in built}
    for name, grp in (("Group A: pattern that looks bought or built", built), ("Group B: apparent unsolicited spam", spam)):
        print(f"\n{name}: {len(grp)} domains, {sum(v[2] for v in grp.values())} links")
        for d, v in sorted(grp.items(), key=lambda kv: -kv[1][2]):
            print(f"  {d}: links {v[2]}, DR {v[3]}, traffic {v[4]}, external links {v[5]}, first seen {v[6]}, "
                  f"anchor '{v[7]}', signals: {'; '.join(v[1])}")
    for d, v in review.items():
        print(f"review: {d}: {v[1]}")

    # healthy after removing toxic
    clean = n_dom - len(toxic)
    print(f"\nreferring domains without the toxic ones: {clean}")
    tgt = Counter()
    for d, v in toxic.items():
        for r in dom[d]:
            tgt[r["Target URL"]] += 1
    print("toxic links by target page:", dict(tgt))
    # foreign-language page that is fine
    for d, rs in dom.items():
        if rs[0]["Language"] not in ("en",) and result[d][0] == "fine":
            print(f"non-English page with no signal (not toxic): {d} ({rs[0]['Language']})")


if __name__ == "__main__":
    main()

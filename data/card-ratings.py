#!/usr/bin/env python3
"""Look up Card Glicko ratings by exact card name (case-insensitive).

Usage: card-ratings.py <name>... e.g. card-ratings.py Remake "King's Court"
"""

import difflib
import json
import sys
from pathlib import Path

rows = [json.loads(line) for line in (Path(__file__).parent / "card-ratings.jsonl").open(encoding="utf-8")]
cards = [r for r in rows if "name" in r]
by_name = {}
for r in cards:
    by_name.setdefault(r["name"].casefold(), []).append(r)
for r in cards:
    for half in r["name"].split("/") if "/" in r["name"] else []:
        by_name.setdefault(half.casefold(), []).append(r)

if len(sys.argv) < 2:
    sys.exit(__doc__.strip())

SCALES = {
    ("kingdom", "current"): "Kingdom cards",
    ("kingdom", "first"): "First-edition cards",
    ("event-project", "current"): "Events and Projects",
    ("landmark", "current"): "Landmarks",
    ("way", "current"): "Ways",
    ("ally", "current"): "Allies",
    ("trait", "current"): "Traits",
    ("prophecy", "current"): "Prophecies",
}
missing, shown, groups = [], set(), {}
for query in sys.argv[1:]:
    found = by_name.get(query.strip().casefold())
    if not found:
        missing.append(query)
    for r in found or []:
        if id(r) not in shown:
            shown.add(id(r))
            groups.setdefault((r["kind"], r["edition"]), []).append(r)
width = max((len(r["name"]) for g in groups.values() for r in g), default=0)
order = list(SCALES) + sorted(set(groups) - set(SCALES))
for n, scale in enumerate(s for s in order if s in groups):
    if n:
        print()
    group = sorted(groups[scale], key=lambda r: r["rank"])
    title = SCALES.get(scale, f"{scale[0]} ({scale[1]})")
    print(f"{title}, best first (rank of {group[0]['of']}):")
    for r in group:
        print(f"  {r['name']:<{width}}  {r['rating']:+5.1f}  #{r['rank']}")
print("\nAverages over all kingdoms, mostly 2-player: a prior, not a verdict. Cards")
print("within about a point are tied; landscapes have their own scale. A high rating")
print("often reflects early copies — never over-buy past your deck's steady-state")
print("Action/draw ratios or force a card onto a board that breaks it. Conversely, a")
print("low global rating never rules out a card that unlocks a loop or fills a missing")
print("role (such as the board's sole village). Where one differs a lot from your view,")
print("ask what usually makes the card strong or weak and what on this board changes that.")
if missing:
    print()
for query in missing:
    close = difflib.get_close_matches(query.casefold(), list(by_name), n=3, cutoff=0.75)
    hint = f" Did you mean: {', '.join(by_name[c][0]['name'] for c in close)}?" if close else ""
    print(f"Not rated: {query}.{hint}")

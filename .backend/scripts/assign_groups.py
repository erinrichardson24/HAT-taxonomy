#!/usr/bin/env python3
"""Assign students to a stage's groups.   Usage: python assign_groups.py STAGE [SEED]

Reads  .backend/groups/students.csv  (handle,background,prefs1,prefs2,prefs3; prefs are ';'-separated
ranked group ids, e.g. "1f;1g;1a") and stages.yaml. Writes roster.yaml.
Hard rule: nobody shares a group with a past groupmate. Soft: preferences, mixed backgrounds, bridges.
"""
import csv
import random
import sys
from itertools import combinations

import yaml

from lib import BACKEND, load_yaml

stage = int(sys.argv[1])
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
cfg = load_yaml(BACKEND / "groups/stages.yaml")["stages"][stage]
roster = load_yaml(BACKEND / "groups/roster.yaml")
gids = list(cfg)

rows = list(csv.DictReader(open(BACKEND / "groups/students.csv", newline="", encoding="utf-8")))
background = {r["handle"]: r["background"] for r in rows}
prefs = {r["handle"]: r[f"prefs{stage}"].split(";") for r in rows}
students = list(background)
size, rest = divmod(len(students), len(gids))
assert rest == 0, f"{len(students)} students cannot split evenly into {len(gids)} groups"

past = roster["assignments"]
met = {pair for groups in past.values() for m in groups.values() for pair in combinations(sorted(m), 2)}
before = {h: g for g, m in past.get(stage - 1, {}).items() for h in m}


def cost(groups):
    c = 0
    for gid, m in groups.items():
        c += 1000 * sum(pair in met for pair in combinations(sorted(m), 2))   # repeated groupmates
        c += sum(prefs[h].index(gid) if gid in prefs[h] else 5 for h in m)     # preference rank
        c += len(m) - len({background[h] for h in m})                         # repeated backgrounds
        c += 3 * len(set(cfg[gid].get("bridge", [])) - {before.get(h) for h in m})  # missing bridges
    return c


best = (float("inf"), None)
for _ in range(5):
    order = rng.sample(students, len(students))
    groups = {g: order[i * size:(i + 1) * size] for i, g in enumerate(gids)}
    current = cost(groups)
    for _ in range(20000):
        a, b = rng.sample(gids, 2)
        i, j = rng.randrange(size), rng.randrange(size)
        groups[a][i], groups[b][j] = groups[b][j], groups[a][i]
        new = cost(groups)
        if new <= current:
            current = new
        else:
            groups[a][i], groups[b][j] = groups[b][j], groups[a][i]
    if current < best[0]:
        best = (current, {g: list(m) for g, m in groups.items()})

cost_, groups = best
for g, m in groups.items():
    print(f"{g}  {cfg[g]['scope']:<45} {', '.join(m)}")
if cost_ >= 1000:
    sys.exit("No arrangement avoids repeat groupmates. Roster not written; try another SEED.")
roster["current"] = stage
roster["assignments"][stage] = groups
(BACKEND / "groups/roster.yaml").write_text("# Written by assign_groups.py. Commit it; do not hand-edit.\n" + yaml.safe_dump(roster, sort_keys=False))
print(f"\nWrote roster for stage {stage} (cost {cost_}). Next: python .backend/scripts/make_codeowners.py")

#!/usr/bin/env python3
"""Print (comma-separated) the reviewers for seams tagged in changed node files.
Usage: seam_reviewers.py PR_AUTHOR CHANGED_FILE..."""
import sys

from lib import ROOT, current_groups, load_yaml

author, files = sys.argv[1], sys.argv[2:]
seams = set()
for f in files:
    if f.startswith("taxonomy/") and f.endswith(".yaml") and (ROOT / f).exists():
        seams.update(load_yaml(ROOT / f).get("seams", []))

groups, _ = current_groups()
reviewers = {h for g in groups if g.get("seam") in seams for h in g["members"]} - {author}
print(",".join(sorted(reviewers)))

#!/usr/bin/env python3
"""Check taxonomy/ and sources.yaml. Exits 1 on errors; warnings are advisory."""
import json
import os
import re
import sys
from difflib import SequenceMatcher
from itertools import combinations

import yaml
from jsonschema import Draft202012Validator

from lib import BACKEND, ROOT, load_yaml, node_files

errors, warnings = [], []


def read(path):
    try:
        return load_yaml(path)
    except yaml.YAMLError as e:
        mark = getattr(e, "problem_mark", None)
        line = f" (line {mark.line + 1})" if mark else ""
        errors.append((path.relative_to(ROOT).as_posix(), f"not valid YAML{line}: {getattr(e, 'problem', e)}. Tip: put text containing a colon in double quotes"))


# --- sources.yaml ---------------------------------------------------------
sources = read(ROOT / "sources.yaml") or {}
for key, s in sources.items():
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(key)):
        errors.append(("sources.yaml", f"source key '{key}' should look like 'lee-see-2004'"))
    if not isinstance(s, dict) or not s.get("citation"):
        errors.append(("sources.yaml", f"'{key}' needs a citation"))
        continue
    if not any(s.get(k) for k in ("doi", "isbn", "url", "no_identifier_reason")):
        errors.append(("sources.yaml", f"'{key}' needs a doi, isbn, url, or no_identifier_reason"))
    if s.get("doi") and not re.fullmatch(r"10\.\d{4,9}/\S+", str(s["doi"])):
        errors.append(("sources.yaml", f"'{key}' has a malformed DOI (expected like 10.1518/hfes.46.1.50_30392, no https://doi.org/ prefix)"))

# --- node files: format ---------------------------------------------------
schema = Draft202012Validator(json.loads((BACKEND / "schema/node.schema.json").read_text()))
nodes, ids = [], set()  # nodes = schema-valid (file, node) pairs; ids = every id seen
for path in node_files():
    where = path.relative_to(ROOT).as_posix()
    data = read(path)
    if data is None:
        continue
    problems = sorted(schema.iter_errors(data), key=lambda e: list(e.path))
    for e in problems:
        field = ".".join(str(p) for p in e.path)
        errors.append((where, f"{field + ': ' if field else ''}{e.message}"))
    if isinstance(data, dict) and isinstance(data.get("id"), str):
        if data["id"] in ids:
            errors.append((where, f"id '{data['id']}' is already used by another file"))
        ids.add(data["id"])
    if not problems:
        nodes.append((where, data))

# --- node files: meaning --------------------------------------------------
parent = {n["id"]: n.get("parent_id") for _, n in nodes}
labels = {}
for where, n in nodes:
    nid = n["id"]
    if where.rsplit("/", 1)[-1] != f"{nid}.yaml":
        errors.append((where, f"file name must be '{nid}.yaml' (same as id)"))
    if n["label"].lower() in labels:
        errors.append((where, f"label '{n['label']}' is already used by '{labels[n['label'].lower()]}'"))
    labels[n["label"].lower()] = nid

    if n["type"] == "dimension" and "parent_id" in n:
        errors.append((where, "dimensions are top-level: remove parent_id"))
    if "parent_id" in n and n["parent_id"] not in ids:
        errors.append((where, f"parent_id '{n['parent_id']}' does not match any node"))

    seen, cur = {nid}, parent.get(nid)
    while cur in parent:
        if cur in seen:
            errors.append((where, "parent_id chain loops back on itself"))
            break
        seen.add(cur)
        cur = parent[cur]

    for r in n.get("relations", []):
        if r["target"] not in ids:
            errors.append((where, f"relation target '{r['target']}' does not match any node"))
    if n["type"] == "case" and not any(r["type"] == "classified_as" for r in n.get("relations", [])):
        errors.append((where, "a case needs at least one 'classified_as' relation"))
    if "deprecated_by" in n and n["deprecated_by"] not in ids:
        errors.append((where, f"deprecated_by '{n['deprecated_by']}' does not match any node"))
    for key in dict.fromkeys(n.get("sources", []) + [d["source"] for d in n.get("source_definitions", [])]):
        if key not in sources:
            errors.append((where, f"source '{key}' is not in sources.yaml"))

# --- advisory: possible duplicates (siblings are skipped: contrasting pairs are expected) ---
names = [(where, n["id"], x.lower()) for where, n in nodes for x in [n["label"], *n.get("aliases", [])]]
for (wa, ia, a), (_, ib, b) in combinations(names, 2):
    if ia != ib and parent[ia] != parent[ib] and SequenceMatcher(None, a, b).ratio() >= 0.85:
        warnings.append((wa, f"'{a}' ({ia}) and '{b}' ({ib}) look very similar. Is one a duplicate?"))

# --- report ---------------------------------------------------------------
ci = os.environ.get("GITHUB_ACTIONS")
for level, items in (("error", errors), ("warning", warnings)):
    for where, msg in items:
        print(f"::{level} file={where}::{msg}" if ci else f"{level.upper()} {where}: {msg}")
print(f"\n{len(nodes)} valid nodes, {len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)

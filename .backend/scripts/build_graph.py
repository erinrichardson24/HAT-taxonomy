#!/usr/bin/env python3
"""Compile taxonomy/ into dist/taxonomy.json (for D3) and dist/kumu.json (Kumu remote blueprint)."""
import json

from lib import ROOT, load_nodes, load_sources

nodes = load_nodes()
live = [n for n in nodes if n["status"] != "deprecated"]
live_ids = {n["id"] for n in live}

elements = [
    {"id": n["id"], "label": n["label"], "type": n["type"], "description": n["definition"],
     "tags": n.get("seams", []), "status": n["status"], "sources": ", ".join(n.get("sources", []))}
    for n in live
]
connections = [{"from": n["parent_id"], "to": n["id"], "type": "contains", "direction": "directed"}
               for n in live if "parent_id" in n]
connections += [
    {"from": n["id"], "to": r["target"], "type": r["type"],
     "direction": "mutual" if r["type"] in ("conflicts_with", "equivalent_to") else "directed"}
    for n in live for r in n.get("relations", []) if r["target"] in live_ids
]

out = ROOT / "dist"
out.mkdir(exist_ok=True)
(out / "taxonomy.json").write_text(json.dumps({"nodes": nodes, "sources": load_sources()}, indent=2))
(out / "kumu.json").write_text(json.dumps({"elements": elements, "connections": connections}, indent=2))
print(f"wrote dist/taxonomy.json ({len(nodes)} nodes) and dist/kumu.json ({len(elements)} elements, {len(connections)} connections)")

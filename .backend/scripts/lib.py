"""Shared helpers."""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2]
BACKEND = ROOT / ".backend"


def load_yaml(path):
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def node_files():
    return sorted((ROOT / "taxonomy").rglob("*.yaml"))


def load_nodes():
    """All node dicts, sorted by id (assumes validate.py passed)."""
    return sorted((load_yaml(p) for p in node_files()), key=lambda n: n["id"])


def load_sources():
    return load_yaml(ROOT / "sources.yaml") or {}


def current_groups():
    """(groups of the current stage, instructor handles). Each group: id, members, plus stages.yaml fields."""
    cfg = load_yaml(BACKEND / "groups/stages.yaml")
    roster = load_yaml(BACKEND / "groups/roster.yaml")
    members = (roster.get("assignments") or {}).get(roster["current"], {})
    groups = [{"id": g, "members": members.get(g, []), **c} for g, c in cfg["stages"][roster["current"]].items()]
    return groups, cfg["instructors"]

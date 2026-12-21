"""Shared helpers."""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2]
BACKEND = ROOT / ".backend"


class _Loader(yaml.SafeLoader):
    """SafeLoader that rejects duplicate keys (plain YAML silently keeps the last one)."""

    def construct_mapping(self, node, deep=False):
        seen = set()
        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=True)
            if key in seen:
                raise yaml.constructor.ConstructorError(
                    "while reading a mapping", node.start_mark, f"found duplicate key '{key}'", key_node.start_mark)
            seen.add(key)
        return super().construct_mapping(node, deep)


def load_yaml(path):
    return yaml.load(Path(path).read_text(encoding="utf-8"), Loader=_Loader)


def node_files():
    return sorted((ROOT / "taxonomy").rglob("*.yaml"))


def load_nodes():
    """All node dicts, sorted by id (assumes validate.py passed)."""
    return sorted((load_yaml(p) for p in node_files()), key=lambda n: n["id"])


def load_sources():
    """All sources from sources/<folder>.yaml, merged into one dict keyed by source key."""
    return {k: v for p in sorted((ROOT / "sources").glob("*.yaml")) for k, v in (load_yaml(p) or {}).items()}


def current_groups():
    """(groups of the current stage, instructor handles). Each group: id, members, plus stages.yaml fields."""
    cfg = load_yaml(BACKEND / "groups/stages.yaml")
    roster = load_yaml(BACKEND / "groups/roster.yaml")
    members = (roster.get("assignments") or {}).get(roster["current"], {})
    groups = [{"id": g, "members": members.get(g, []), **c} for g, c in cfg["stages"][roster["current"]].items()]
    return groups, cfg["instructors"]

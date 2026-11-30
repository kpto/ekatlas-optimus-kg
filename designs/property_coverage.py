"""Range coverage: how much of OptimusKG's property payload a produced graph carries.

Reads a project's built `graph.jsonl` and, for every OptimusKG node/edge label in
`optimus_property_keys.json`, reports how many of that label's property keys are
present on the produced records, and the overall count.

Usage (from the repo root, inside a project's environment):

    uv run --directory graph-reproduction python ../designs/property_coverage.py graph-reproduction
"""
from __future__ import annotations

import json
import os
import sys

INTERNAL = {
    "kind", "type", "build_key", "source_build_key", "target_build_key",
    "_kg_binding_symbol",
}


def main() -> int:
    project = sys.argv[1] if len(sys.argv) > 1 else "."
    here = os.path.dirname(os.path.abspath(__file__))
    keys = json.load(open(os.path.join(here, "optimus_property_keys.json")))
    graph = os.path.join(project, "build", "graph.jsonl")

    present: dict[str, set[str]] = {}
    counts: dict[str, int] = {}
    for line in open(graph):
        r = json.loads(line)
        present.setdefault(r["type"], set()).update(k for k in r if k not in INTERNAL)
        counts[r["type"]] = counts.get(r["type"], 0) + 1

    total = present_total = 0
    print(f"graph: {graph}")
    for section in ("node", "edge"):
        print(f"\n== {section} labels: property coverage ==")
        for label, props in sorted(keys[section].items()):
            rec = label.replace(" ", "_")
            got = present.get(rec, set())
            have = [p for p in props if p in got]
            total += len(props)
            present_total += len(have)
            missing = [p for p in props if p not in got]
            print(f"  {rec:38} {len(have):>2}/{len(props):<2} rows={counts.get(rec, 0):>8}"
                  f"  missing: {', '.join(missing) if missing else '-'}")

    print(f"\n== overall: {present_total}/{total} OptimusKG property keys present"
          f" ({100 * present_total // total}%) ==")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

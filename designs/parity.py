"""Parity: the reproduction's range against OptimusKG's schema and a prior real build.

Three columns per label/property:
  - ``target``  a key OptimusKG's schema declares for that label;
  - ``prior``   a key a prior OptimusKG-shaped build actually produced
                (``reference/source-build/property_coverage.json``);
  - ``here``    a key the reproduction's produced ``graph.jsonl`` carries.

The point is the *differences*: target-but-absent-here (with the prior build's
declared reason where one exists) is the reproduction's range gap; here-but-absent-
in-prior is where the reproduction adds a property of its own.

Usage (repo root, inside the project's environment):

    uv run --directory graph-reproduction python ../designs/parity.py graph-reproduction
"""
from __future__ import annotations

import json
import os
import sys

INTERNAL = {"kind", "type", "build_key", "source_build_key", "target_build_key",
            "_kg_binding_symbol"}
ROOT = "/home/paul/Repos/ekatlas-optimus-kg"


def _prior_present() -> dict[str, set[str]]:
    prior = json.load(open(os.path.join(ROOT, "reference", "source-build",
                                        "property_coverage.json")))
    present: dict[str, set[str]] = {}
    for field in ("node_key_counts", "edge_key_counts"):
        for qualified in (prior.get(field) or {}):
            label, _, key = qualified.partition(".")
            present.setdefault(label.replace(" ", "_"), set()).add(key)
    return present


def main() -> int:
    project = sys.argv[1] if len(sys.argv) > 1 else "."
    keys = json.load(open(os.path.join(ROOT, "designs", "optimus_property_keys.json")))
    prior = _prior_present()

    here: dict[str, set[str]] = {}
    for line in open(os.path.join(project, "build", "graph.jsonl")):
        r = json.loads(line)
        here.setdefault(r["type"], set()).update(k for k in r if k not in INTERNAL)

    matched = gap = added = 0
    rows = []
    for section in ("node", "edge"):
        for label, props in sorted(keys[section].items()):
            rec = label.replace(" ", "_")
            h, p = here.get(rec, set()), prior.get(rec, set())
            m = [x for x in props if x in h]
            g = [x for x in props if x not in h]
            a = [x for x in h if props and x not in props]
            matched += len(m)
            gap += len(g)
            added += len(a)
            rows.append((rec, len(props), len(m), len(g), len(a), g, a))

    print(f"reproduction: {project}\n")
    print(f"{'label':40} {'target':>6} {'here':>5} {'gap':>4} {'extra':>5}")
    for rec, t, m, g, a, gk, ak in sorted(rows, key=lambda r: (-r[3], r[0])):
        if g or a or m:
            print(f"{rec:40} {t:>6} {m:>5} {g:>4} {a:>5}")
    print(f"\n== target keys present here: {matched} | gap (target - here): {gap}"
          f" | extra (here - target): {added} ==")

    print("\n== the gap by label, with the prior build's reason where recorded ==")
    prior_reasons = json.load(open(os.path.join(ROOT, "reference", "source-build",
                                                "property_coverage.json"))).get(
        "absent_with_declared_reason") or {}
    for rec, t, m, g, a, gk, ak in sorted(rows, key=lambda r: (-r[3], r[0])):
        if gk:
            reasons = {k: prior_reasons.get(k) for k in gk if k in prior_reasons}
            notable = ", ".join(sorted({v for v in reasons.values() if v})) or "-"
            print(f"  {rec:40} missing {len(gk):>2}: {', '.join(gk[:8])}"
                  f"{' …' if len(gk) > 8 else ''}   [prior-build reason: {notable}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

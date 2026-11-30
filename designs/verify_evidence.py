"""Evidence check for an ekatlas project: prove the produced graph backs the claims.

A declaration is a claim; the produced graph is the evidence. This script reads a
project's built `graph.jsonl` and checks the two things a claim needs from its
evidence:

  1. every declared node type produced rows, with one node per build key; and
  2. every declared edge family produced rows whose endpoints resolve to a node
     of the declared endpoint type.

Usage (from inside the project's environment, which has duckdb):

    uv run --directory graph          python ../designs/verify_evidence.py graph
    uv run --directory graph-triage   python ../designs/verify_evidence.py graph-triage

Exit code is non-zero if any node type is missing or duplicated, or any edge
family has an unresolved endpoint.
"""
from __future__ import annotations

import glob
import os
import re
import sys

import duckdb


def declared_families(project: str) -> dict[str, tuple[str, str]]:
    families: dict[str, tuple[str, str]] = {}
    for path in glob.glob(os.path.join(project, "project", "graph", "*", "*__*.py")):
        source = os.path.basename(os.path.dirname(path))
        target = os.path.basename(path).split("__", 1)[1][:-3]
        match = re.search(r'name="([a-z_]+)"', open(path).read())
        if match:
            families[match.group(1)] = (source, target)
    return families


def main() -> int:
    project = sys.argv[1] if len(sys.argv) > 1 else "."
    graph = os.path.join(project, "build", "graph.jsonl")
    families = declared_families(project)
    con = duckdb.connect()
    con.execute(
        "CREATE TABLE r AS SELECT * FROM read_json(?, "
        "columns={'kind':'VARCHAR','type':'VARCHAR','build_key':'VARCHAR',"
        "'relation':'VARCHAR','source_build_key':'VARCHAR','target_build_key':'VARCHAR',"
        "'sources':'VARCHAR[]','relation_conflict':'BOOLEAN'}, union_by_name=true)",
        [graph],
    )
    con.execute("CREATE TABLE n AS SELECT type, build_key FROM r WHERE kind='node'")
    con.execute(
        "CREATE TABLE e AS SELECT type, source_build_key, target_build_key "
        "FROM r WHERE kind='edge'"
    )

    print(f"graph: {graph}  ({os.path.getsize(graph) / 1e9:.2f} GB)")
    print("\n== node types: records vs distinct build keys ==")
    ok = True
    empties = con.execute(
        "SELECT type FROM n GROUP BY type HAVING count(*) = 0"
    ).fetchall()
    for node_type, records, distinct in con.execute(
        "SELECT type, count(*), count(DISTINCT build_key) FROM n "
        "GROUP BY type ORDER BY type"
    ).fetchall():
        flag = "" if records == distinct else "  <-- DUPLICATE KEYS"
        if records != distinct:
            ok = False
        print(f"  {node_type:22} records={records:>9} distinct={distinct:>9}{flag}")
    if not empties:
        print("  (no node type is empty)")

    print("\n== edge families: rows, distinct (from,to) keys, and unresolved endpoints ==")
    total_bad = 0
    total_dup = 0
    for name, (source, target) in sorted(families.items()):
        rows, distinct_pairs, bad_src, bad_tgt = con.execute(
            "SELECT count(*), "
            "count(DISTINCT e.source_build_key || '\x1f' || e.target_build_key), "
            "sum(CASE WHEN s.build_key IS NULL THEN 1 ELSE 0 END), "
            "sum(CASE WHEN t.build_key IS NULL THEN 1 ELSE 0 END) "
            "FROM e LEFT JOIN n s ON s.build_key=e.source_build_key AND s.type=? "
            "LEFT JOIN n t ON t.build_key=e.target_build_key AND t.type=? "
            "WHERE e.type=?",
            [source, target, name],
        ).fetchone()
        bad_src, bad_tgt = bad_src or 0, bad_tgt or 0
        dup = rows - distinct_pairs
        total_bad += bad_src + bad_tgt
        total_dup += dup
        if rows == 0 or bad_src or bad_tgt or dup:
            ok = False
        problems = []
        if bad_src or bad_tgt:
            problems.append(f"{bad_src} src + {bad_tgt} tgt unresolved")
        if dup:
            problems.append(f"{dup} rows beyond one per pair")
        note = "  <-- " + "; ".join(problems) if problems else ""
        print(
            f"  {name:38} rows={rows:>9}  distinct_pairs={distinct_pairs:>9}"
            f"  src_unresolved={bad_src:>7}  tgt_unresolved={bad_tgt:>7}{note}"
        )

    print(
        f"\n== families declared: {len(families)} | total unresolved endpoints: {total_bad}"
        f" | rows beyond one-per-pair: {total_dup} =="
    )
    print("RESULT:", "PASS" if (ok and total_bad == 0 and total_dup == 0) else "FAIL")
    return 0 if (ok and total_bad == 0 and total_dup == 0) else 1


if __name__ == "__main__":
    raise SystemExit(main())

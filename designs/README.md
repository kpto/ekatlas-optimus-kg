# Three designs from one recovered semantics

This directory holds three ekatlas graph designs of the same subject — the
biomedical graph that OptimusKG is — over one shared recovery of its semantics.

## The thesis

OptimusKG has **no *use*-purpose** (no question it answers for a named consumer).
It has a *supply* purpose — "be a reusable, traceable integration substrate" — and
it presents that as a purpose-free rule: *integrate faithfully, interconnect
maximally, resolve deterministically*. That framing is itself a choice. Integration
exists only where sources describe the same things *differently*, so every
bridging step adds an **assumption** (two accessions denote one entity; two
relations are comparable; two scores are commensurable; a subset stands for the
whole). OptimusKG makes those assumptions and hides them as deterministic rules.
Strip the data — which belongs to the sources — and its only content is the
**equivalence structure** it applies: one identity space, one relation space, one
schema. OptimusKG *is* that canonicalization.

The ekatlas move is not to copy the pipeline but to **author the claim OptimusKG
never made** — and, in the third variant, to reproduce the canonicalization with
its equivalences declared. The recovery supplies the claims; the three variants
supply three different purposes and so three different arguments:

- **A — full scope** (`graph/`): OptimusKG's schema over the sources, rooted on
  OptimusKG's own implicit purpose — **cross-domain connection for hypothesis
  generation**. Breadth is content for one use. Identity stays fragmented across
  sources (declared as limitations).
- **B — bounded** (`graph-triage/`): one decision, one consumer —
  **drug-disease evidence triage** — where the source disagreement OptimusKG
  collapses into a flagged column becomes the graph's subject.
- **C — the reproduction** (`graph-reproduction/`): the **canonicalization** itself
  — one identity, relation and schema space — with every equivalence declared and
  judgeable. This is the graph OptimusKG defines, reproduced; see
  `C-reproduction.md`.

Together they are the demonstration: the same recovered semantics under three
purposes, and the difference between the read-backs *is* the argument that a graph
is an argument, not a pipeline.

## Shared vs. different

| | Shared | Different |
| --- | --- | --- |
| **Recovery** (`RECOVERED-SEMANTICS.md`) | identity policy, relation semantics and priority, provenance meaning, evidence-grade caveat, coverage/absence, divergences | — |
| **Schema** | the concepts (gene, disease, drug, …) and their claims | A and C carry 10 / 27; B carries 4 / 5 |
| **Identity** | — | A: fragmented per source; C: canonical, crosswalks declared; B: partial |
| **Root purpose** | — | A: cross-domain connection; B: drug-disease triage; C: cross-source addressability |

## Index

| Path | What it is |
| --- | --- |
| `RECOVERED-SEMANTICS.md` | the shared recovery: the cross-cutting meaning units, per-record claim ledger, policy/absence/divergence ledgers |
| `C-reproduction.md` | Design C: what OptimusKG is (a canonicalization) and what a reproduction of it must be |
| `comparison.md` | the reproduction vs OptimusKG: what matches, the range gap by class, and the semantics issues / hidden assumptions it exposes |
| `source-parity.md` | per-family source parity: the same sources vs the declared substitutions/gaps |
| `primekg-unfolding.md` | whether the PrimeKG `gene_gene` dependency can be unfolded to its primary databases (research) |
| `optimus_property_keys.json` | OptimusKG's per-label property keys (the range target) |
| `property_coverage.py` / `parity.py` | range metrics: present-vs-missing per label; reproduction vs prior build vs schema |
| `../graph/DESIGN.md` | Design A: the full-scope argument |
| `../graph-triage/DESIGN.md` | Design B: the bounded argument |
| `../graph-reproduction/DESIGN.md` | Design C: the reproduction's argument |
| `verify_evidence.py` | the "full argument" check: records == distinct per node type; 0 unresolved endpoints per family |

## Status and evidence

Each design is a real, gated ekatlas project whose **produced graph backs every
declared claim**, verified independently with `designs/verify_evidence.py` (per
node type `records == distinct build_key`; per edge family zero endpoints that
fail to resolve to a node of the declared type):

```console
# Design A — full scope (10 node types, 27 edge families)
$ (cd graph && uv run pytest -q && uv run pyright)      # 10 passed; 0 errors
$ (cd graph && uv run ekatlas check --project project)  # Nodes (10), Edges (27), ... Bindings (60)
$ (cd graph && uv run ekatlas run --project project)    # 323,787 nodes, 21,408,242 edges, 0 failures
$ uv run --directory graph python ../designs/verify_evidence.py .
  families declared: 27 | total unresolved endpoints: 0     RESULT: PASS

# Design B — bounded (4 node types, 5 edge families)
$ (cd graph-triage && uv run pytest -q && uv run pyright)   # 10 passed; 0 errors
$ (cd graph-triage && uv run ekatlas run --project project) # 122,824 nodes, 157,652 edges, 0 failures
$ uv run --directory graph-triage python ../designs/verify_evidence.py .
  families declared: 5 | total unresolved endpoints: 0      RESULT: PASS

# Design C — the reproduction (canonical identity + relation space)
$ (cd graph-reproduction && uv run pytest -q && uv run pyright)   # 10 passed; 0 errors
$ (cd graph-reproduction && uv run ekatlas check --project project)
Project: optimus_kg — Nodes (10), Edges (27), Source relations (26), Derived relations (58), Bindings (68)
$ (cd graph-reproduction && uv run ekatlas run --project project)  # 277,312 nodes, 21,406,897 edges, 0 failures
$ uv run --directory graph-reproduction python ../designs/verify_evidence.py .
  families declared: 27 | total unresolved endpoints: 0 | rows beyond one-per-pair: 0   RESULT: PASS
  # identity: 33,168 (disease,gene) pairs asserted by BOTH disgenet and open_targets under one key
  # relation: disease_gene rows == distinct pairs; merged edges carry union sources + relation_assertions; conflict flag demonstrated
  # range: 456/459 property keys (99%); the five exposure families read the CTD exposure events and carry 33/33 — see comparison.md
```

The evidence was produced from the releases in `sources/` through the
declarations, including project-local decoders for the formats the bundled reader
does not cover (OBO-graph JSON, PrimeKG, Reactome, CTD banner CSV, OnSIDES zip)
and declared derived relations for every real transformation (identity crosswalks,
array expansions, key normalization, relation collapse and conflict).

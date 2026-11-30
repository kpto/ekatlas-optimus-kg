# Ekatlas OptimusKG — three graph designs over one recovered semantics

This repository re-expresses **OptimusKG**, a large biomedical knowledge graph,
as **ekatlas arguments**: a claim about what the graph asserts, plus the evidence
a data pipeline produces to back it. A declaration alone is a *claim*; only a
produced graph makes it an *argument*.

It contains **three graph designs** built on **one shared recovery** of
OptimusKG's semantics, plus the downloadable sources they are built from.

## The three variants

| | **A — full scope** | **B — bounded** | **C — reproduction** |
| --- | --- | --- | --- |
| project | `graph/` | `graph-triage/` | `graph-reproduction/` |
| root purpose | cross-domain connection for hypothesis generation | drug–disease evidence triage | cross-source addressability (the canonicalization) |
| record kinds | **10** node types, **27** edge families | **4** node types, **5** edge families | **10** node types, **27** edge families |
| declarations | 22 source + 12 derived relations, 60 bindings | 8 source + 7 derived relations, 13 bindings | 22 source + **30** derived relations, 60 bindings |
| identity | fragmented per source | partial | **canonical — crosswalks declared** |
| produced evidence | **323,787 nodes, 21,408,242 edges** | **122,824 nodes, 157,652 edges** | **279,044 nodes, 21,377,516 edges** |
| range (property payload) | — | — | **271/459 keys (59%)** vs the schema |
| argument check | `verify_evidence.py graph` → **PASS** | `verify_evidence.py graph-triage` → **PASS** | `verify_evidence.py graph-reproduction` → **PASS** (identity + relation space) |

All three are real, gated ekatlas projects: every declared node type and edge
family **produces rows**, every node type has one record per build key, and every
edge endpoint resolves to a node of its declared type. `pytest`, `pyright`,
`ekatlas check`, `ekatlas workflow` and `ekatlas run` all pass.

## Why three, and why these

OptimusKG has **no *use*-purpose** — no question it answers for a named consumer.
It has a **supply purpose**: to be a reusable, traceable integration substrate,
presented as a purpose-free rule — *integrate faithfully, interconnect maximally,
resolve deterministically*. That framing is itself a choice. What is possible
without a use is **transcription** (carrying each source's rows as they are — a
re-publication that makes no claim of its own); what is **not** possible is
**integration** (connecting sources, which adds at least an identity claim, and a
claim needs a criterion). Integration exists only where sources describe the same
things *differently*, so every bridging step adds an **assumption**: that two
accessions denote one entity, that two relations are comparable, that two scores
are commensurable, that a subset stands for the whole. OptimusKG makes those
assumptions and hides them as deterministic rules; a rule like "lowest priority
wins" answers *which* relation to keep, never *whether keeping it is right*,
because correctness is relative to a use.

Strip the data — which belongs to the sources — and OptimusKG's only content is
the **equivalence structure** it applies: one identity space, one relation space,
one schema. **OptimusKG is that canonicalization.** The three variants are three
honest responses to it:

- **A — the schema over the sources.** Keeps OptimusKG's own implicit purpose
  (cross-domain connection) and makes it first-order. Breadth is content for one
  use; identity stays fragmented across sources, declared as limitations. A is the
  *audit*: it shows ekatlas can carry the whole thing, and exposes where
  OptimusKG's rules lack justification.
- **B — one use.** Takes the one part where a *use* is genuinely needed (the
  drug–disease disagreement OptimusKG collapses into a flagged column: 339 pairs
  asserted as both an indication and a contraindication) and makes it the subject.
  B is the *showcase*.
- **C — the reproduction.** Reproduces the canonicalization itself: one identity,
  relation and schema space, with every equivalence declared and judgeable. This is
  what makes it *OptimusKG-equivalent* — same identity merges, same relation
  collapse, same schema mapping, same coverage — but with the equivalences visible
  instead of hidden. See `designs/C-reproduction.md`.

**Together they are the point.** The same recovered semantics under three
purposes; the difference between the read-backs *is* the argument that a graph is
an argument, not a pipeline. All three stand on `designs/RECOVERED-SEMANTICS.md`.

## Repository layout

```
sources/                the downloaded public releases the graphs build from (see MANIFEST.md)
reference/              OptimusKG evidence: manuscript, docs, schema, and a prior build
designs/
  README.md               the three variants, their shared argument, and the evidence
  RECOVERED-SEMANTICS.md  the shared recovery all three stand on
  C-reproduction.md       what OptimusKG is (a canonicalization) and what a reproduction must be
  verify_evidence.py      the "full argument" check: records==distinct, 0 unresolved endpoints
graph/                  Design A — full scope (10 nodes, 27 families)
graph-triage/           Design B — bounded (4 nodes, 5 families)
graph-reproduction/     Design C — the reproduction (canonical identity space)
```

Each design is an ekatlas project: `DESIGN.md` states its argument;
`project/graph/` declares the records (what it asserts); `project/relation/`
declares what the domain contains; `project/binding/` states how a relation
fulfils a record; `project/modules/` holds project-local decoders for the source
formats ekatlas does not bundle (OBO-graph JSON, PrimeKG, Reactome, the CTD
banner CSV, the OnSIDES zip); `journal/events/` is the append-only decision ledger.

## Build and verify

```console
# Design A
cd graph
uv run pytest -q && uv run pyright            # gates
uv run ekatlas check --project project        # read the authored argument
uv run ekatlas run --project project          # 323,787 nodes / 21,408,242 edges
uv run --directory graph python ../designs/verify_evidence.py .   # RESULT: PASS

# Design B
cd graph-triage && uv run ekatlas run --project project   # 122,824 nodes / 157,652 edges
uv run --directory graph-triage python ../designs/verify_evidence.py .   # RESULT: PASS

# Design C
cd graph-reproduction && uv run ekatlas run --project project
uv run --directory graph-reproduction python ../designs/verify_evidence.py .   # RESULT: PASS
```

## Review surfaces

```console
# Design Viewer (the argument) and Iteration Console (the decision ledger)
(cd graph              && uv run ekatlas up --project project --snapshot build/workflow_plan.json --port 8787 --no-open)
(cd graph-triage       && uv run ekatlas up --project project --snapshot build/workflow_plan.json --port 8788 --no-open)
(cd graph-reproduction && uv run ekatlas up --project project --snapshot build/workflow_plan.json --port 8789 --no-open)
```

Design A: http://127.0.0.1:8787/ and http://127.0.0.1:8787/console/
Design B: http://127.0.0.1:8788/ and http://127.0.0.1:8788/console/
Design C: http://127.0.0.1:8789/ and http://127.0.0.1:8789/console/

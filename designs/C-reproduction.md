# Design C — the reproduction (the canonicalization)

`graph-reproduction/` is the third variant: the **reproduction proper** of
OptimusKG. Variant A keeps OptimusKG's schema but leaves identity fragmented
across sources; variant B commits to one use. Variant C does what OptimusKG
actually *is* — it **canonicalizes** the sources into one identity, relation and
schema space — and declares the equivalences that do it.

## What OptimusKG is, and therefore what a reproduction is

Strip the data (which belongs to the sources) and the only thing OptimusKG adds
is an **equivalence structure**:

- many sources' entities → **one identity space** (CURIE-keyed nodes);
- many sources' relations → **one relation space** (at most one edge per pair);
- many sources' fields → **one schema** (typed properties);
- provenance preserved.

Its "knowledge" is exactly those equivalences — *this accession is that entity;
these relations are comparable and this one represents them; these fields are the
same property.* So a reproduction is not a copy of the data; it is a
**reproduction of the canonicalization**, and the graph is *equivalent* when it
realises the same equivalences (same identity merges, same relation collapse,
same property mapping, same coverage).

## The purpose

**Purpose.** Make the assertions of the pinned sources jointly addressable in one
identity, relation and schema space — one key per entity, at most one edge per
pair, one schema per property — so a cross-source question can be asked and
counted without re-harmonizing the sources.

**Consumer.** Anyone with a cross-source question (join DisGeNET to Open Targets,
Bgee to a pathway, CTD to a gene), and a reviewer who must judge the
canonicalization.

**Limitation.** This is an *interoperability* purpose, not a domain decision: the
graph does not answer a question of its own; it makes the sources' assertions
answerable together. Its entire epistemic weight sits in the equivalences — an
identity merge can be wrong, a collapse can be wrong — so they are declared, not
hidden.

## Where C differs from A and B

| | A — full scope | B — bounded | **C — reproduction** |
| --- | --- | --- | --- |
| schema | 10 / 27 | 4 / 5 | **10 / 27** |
| identity | fragmented (per-source key spaces) | partial | **canonical — crosswalks applied** |
| equivalences | declared as limitations only | declared | **declared as their own relations** |
| what it is | the schema over the sources | one use on the space | **the space OptimusKG defines** |
| what it proves | ekatlas can carry the schema | the philosophy buys a use | **the canonicalization can be reproduced and judged** |

A and C share the schema layer; the difference is precisely the thing that makes
OptimusKG OptimusKG: the **identity crosswalks**. In A a DisGeNET gene (NCBI) and
an Open Targets gene (Ensembl) are two nodes; in C they are one, because a
declared relation states that the two accessions denote the same entity — with
its evidence and its limitation.

## The declared equivalences (the claims the reproduction makes)

Each is a `DerivedRelation` with a `Purpose`, a `Claim` and a `Limitation`:

- **gene identity** — HGNC approved symbol ⋈ Open Targets approvedSymbol →
  `(ncbi_id, ensembl_id)`. Claim: a symbol that agrees denotes one gene.
  Limitation: symbol equality is the only evidence; it can merge distinct loci or
  drop renamed genes.
- **disease identity** — Open Targets `dbXRefs` UMLS ids → `(umls_id, disease_id)`.
  Claim: the xref is an identity statement. Limitation: it is only as complete and
  as correct as the release's xrefs.
- **relation collapse** — one edge per ordered pair and label, the relation chosen
  by the deterministic priority, with `relation_assertions` and
  `relation_conflict` retained. Claim: one representative. Limitation: the
  representative is one of several assertions, not a verdict.
- **property mapping / schema** — the typed property schema each field is
  carried under.

Identifiers the crosswalks do not cover stay in their **native space** (the
equivalent of OptimusKG's unresolved-identifier policy), and each binding states
that shortfall rather than inventing a merge.

## Range — the property payload

Topology and identity are the graph's *spine*; OptimusKG's content is also its
**type-specific property payload** (144 distinct keys across the labels: gene 28,
drug 38, disease 18, phenotype 19, the GO/UBO/MeSH terms ~6 each, pathway 3;
edges 3–33 each — evidence scores, xrefs, synonyms, clinical phase, expression
rank, CTD observations, …). The reproduction's *range* is measured against that
payload:

- `designs/optimus_property_keys.json` — the target keys per label.
- `designs/property_coverage.py <project>` — present vs missing per label and the
  overall count.

Baseline before the payload build: **74/459 keys present (16%)** — the spine
(`name`, `sources`, `relation`, `relation_assertions`, `relation_conflict`) and
nothing else. **After the payload build: 291/459 (63%)**. **After the CTD
exposure wiring: 441/459 (96%)**. **After the Open Targets prefix partition and
the DrugCentral concept payload: 456/459 (99%)** — gene **28/28**, drug 37/38,
disease **18/18**, phenotype **18/19**, anatomy 6/6, GO ×3 6/6, exposure 4/4,
pathway 3/3; `disease_gene` 13/13, `drug_disease` 9/9, `drug_gene` 8/8,
`drug_phenotype` 9/9, and **all six exposure families 33/33** (they read the CTD
exposure events, so the exposure profile populates). Every added key is a
`PropertySlot` with an inline `Meaning` (what it asserts), filled from the source
that states it, or left absent — never fabricated, and never justified by naming
an external artifact. The gap and what it exposes are in `comparison.md`.

## Status — built and verified (identity **and** relation space)

- **gates:** `pytest` 10 passed; `pyright` 0 errors; `ekatlas check` → Nodes (10),
  Edges (27), Source relations (26), **Derived relations (56)**, Bindings (68), no
  review notes.
- **build:** `ekatlas run` → **279,654 nodes, 21,433,395 edges**, 0 failures.
- **argument check:** `designs/verify_evidence.py graph-reproduction` →
  **RESULT: PASS** — 27 families, **0 unresolved endpoints**, all node types
  `records == distinct`, and **0 rows beyond one-per-pair** (every family
  `rows == distinct (from,to) pairs`).
- **identity canonicalization:** **33,168** (disease, gene) pairs are asserted by
  **both** DisGeNET and Open Targets under one shared key (e.g.
  `MONDO_0001056::DIS-GEN::ENSG00000066468`). As the spaces merged, gene records fell
  **122,695 → 83,454** and disease records **50,636 → 44,753**.
- **relation canonicalization (the invariant):** a declared step
  (`project/modules/relation_collapse.py`, visible in `ekatlas workflow`) groups
  each family by `(from,to)`, keeps the representative relation by the recovered
  priority table (**30 entries**), unions the `sources`, retains every
  `relation_assertions` statement, and sets `relation_conflict` for the **7**
  mutually-exclusive groups. `disease_gene` went **10,654,231 → 9,786,964** rows
  (== pairs); a merged edge reads
  `sources=['disgenet','open_targets']`, `relation_assertions=['disgenet|ASSOCIATED_WITH','open_targets|ASSOCIATED_WITH']`;
  and `relation_conflict` is demonstrated (`relation='AGONIST'`, assertions
  `AGONIST`+`ANTAGONIST`).
- **still declared, not hidden:** the drug crosswalk (RxNorm↔ChEMBL) *is*
  derivable from DrugCentral's `identifier` table but its 1.4 GB PostgreSQL dump
  needs a project-local decoder and is staged — so no equivalence is fabricated and
  a both-source drug stays two records; unmapped ids (~46% of DisGeNET disease ids,
  ~1% of PrimeKG/CTD) stay native.

The crosswalks are declared `DerivedRelation`s (`gene_identity`, `disease_identity`,
`disease_mesh_identity`, `phenotype_identity`) with a `Claim` and a `Limitation`,
and the collapse is a declared operation, applied in declared relations/steps
before binding — never in an adapter. Evidence and decisions are in
`graph-reproduction/DESIGN.md` and `graph-reproduction/journal/events/`.

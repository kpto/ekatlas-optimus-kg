# Comparison — the reproduction against OptimusKG

The reproduction (`graph-reproduction/`) is measured against OptimusKG along three
axes. "Equivalent" is continuous, not a flag: structural parity is complete, range
parity is where the differences — and the signal — live.

## 1. What matches (the control)

| axis | OptimusKG | reproduction | status |
| --- | --- | --- | --- |
| schema | 10 node types, 27 edge families | 10 / 27, same labels | **match** |
| identity space | gene→Ensembl, disease→canonical, phenotype→HPO | declared crosswalks, same | **match** |
| relation space | one edge per (from,to,label), representative by priority | declared collapse, same | **match** |
| provenance of an edge | — | `sources` (union) + `relation_assertions` + `relation_conflict` | **match, and declared** |

## 2. Range (the difference)

Measured on 459 per-label property slots (`designs/property_coverage.py`):

| | keys present |
| --- | --- |
| OptimusKG schema (`schema_config.yaml`) | 144 distinct / 145 counted |
| a prior OptimusKG-shaped build (`reference/source-build`) | **106 / 145** (39 absent with a reason) |
| this reproduction, before the payload build | 74 / 459 (16%) |
| **this reproduction, after** | **271 / 459 (59%)** |

Per label: gene **28/28**, drug **34/38**, disease 12/18, phenotype 9/19, anatomy
6/6, GO ×3 6/6, exposure 4/4, pathway 3/3; edges — `disease_gene` 13/13,
`disease_phenotype` 14/14, `anatomy_gene` 5/5, GO-gene ×3 6/6,
`exposure_disease` 28/33.

## 3. The gap, classified (each with its reason, not hidden)

| class | examples | reason |
| --- | --- | --- |
| **source absent (substituted)** | the 30 CTD exposure-event fields on each of the five PrimeKG-backed exposure families | those families come from PrimeKG (interactions), not exposure events |
| **licence-absent** | disease/phenotype `concept_ids`, `umls_cui`, `snomed_*`, `cui_semantic_type`; drug `accession_numbers`, `unique_ingredient_identifier` | DrugBank / UMLS / SNOMED terms are not in the pinned public releases |
| **not in the decoded source** | drug `type`, `accession_numbers`, `source_ids`; CTD `age_*` buckets | the DrugCentral `structures` table lacks them (UNII/DrugBank sit in `identifier`, not joined); the release's age qualifiers cannot produce the buckets |
| **not stated in the sources** | phenotype `code`, `obsolete_terms`, OnSIDES `drug_phenotype` phase/reference ids | the pinned releases state no value |
| **transport collision** | `type` on drug/disease/phenotype | the file target reserves `type` for the record label |

## 4. What it exposes (the point of doing it)

Reproducing the range forces every hidden decision into a declaration, and the
comparison turns up real semantic issues and assumptions:

- **Identity merges are assumptions.** The crosswalks are now reviewable claims:
  gene by *agreeing symbol*, disease by *xref*, phenotype by *UMLS→HPO*. Their
  coverage is visible — e.g. ~46% of DisGeNET disease ids are unmapped and stay
  native — so the loss is a stated limitation, not an invisible one.
- **Incommensurable evidence was bagged together.** OptimusKG stores
  DisGeNET's and Open Targets' scores in one flat `properties` blob under the same
  edge, inviting comparison. Here they are **separate named properties**
  (`disgenet_score` vs `evidence_score`), so their incomparability is explicit.
- **The "canonical relation" is arbitrary and now judgeable.** 39,493 pairs are
  multi-source; the representative is chosen by a priority table with **no stated
  justification**; genuine conflicts are flagged, not adjudicated. The reproduction
  makes the rule a claim with a limitation.
- **Scope filters are exposed.** Species/GO-aspect/prefix bucketing and the
  existence of a family like `drug_biological_process` (Open Targets indications
  whose disease id is a `GO_*` term) are now declared choices.
- **Typing is under-specified.** OptimusKG types array-valued properties as `str[]`
  (a string type); the reproduction carries real arrays — the schema and the data
  disagree.
- **A transport collision, surfaced.** OptimusKG's drug property named `type`
  cannot be carried under this project's file transport, which reserves `type` for
  the record label — a concrete place where OptimusKG's flat property bag is not
  representable without a naming decision.
- **Transcription vs assertion, split.** To add a key under ekatlas you must state
  what it asserts. Much of the absent payload is pure carried data with no claim
  beyond "source X wrote it" — the reproduction records that split, which the
  original cannot.

## 5. Verdict

The reproduction is **structurally equivalent and range-parity 48%**, with the
remaining gap fully enumerated and reasoned. It is *not* a byte-equivalent drop-in:
that needs the DrugCentral decoder, the nested-structure declarations, and the
Parquet + LCC targets. What it *is*: the same canonicalization OptimusKG applies,
in both identity and relation space, carrying half its payload — and, unlike
OptimusKG, every equivalence and every absence is a declared, judgeable claim.

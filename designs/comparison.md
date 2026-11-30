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
| this reproduction, after the first payload build | 271 / 459 (59%) |
| **this reproduction, after the reachable-key build** | **291 / 459 (63%)** |

Per label: gene **28/28**, drug **37/38**, disease 12/18, phenotype 9/19, anatomy
6/6, GO ×3 6/6, exposure 4/4, pathway 3/3; edges — `disease_gene` 13/13,
`disease_phenotype` 14/14, `anatomy_gene` 5/5, GO-gene ×3 6/6,
`exposure_disease` **33/33**, `drug_gene` **8/8**, `drug_disease` **9/9**,
`drug_phenotype` **9/9**, `drug_biological_process` **5/5**, `drug_drug` 5/6.

## 3. The gap, classified (each with its reason, not hidden)

| class | examples | reason |
| --- | --- | --- |
| **source absent (substituted)** | the 30 CTD exposure-event fields on each of the five PrimeKG-backed exposure families | those families come from PrimeKG (interactions), not exposure events; only `exposure_disease` carries the CTD event payload |
| **licence-absent** | disease/phenotype `concept_ids`, `concept_names`, `umls_cui`, `snomed_*`, `cui_semantic_type` | UMLS / SNOMED terms are not carried as node properties from the pinned public releases, even where a source row states a CUI for a join |
| **not derivable from the pinned source** | `drug_drug.interaction_description` | DrugCentral's `ddi` table states description text for a therapeutic-class/name pair, not for the parent-child molecule pair the DRG-DRG edge connects; the per-molecule description is a DrugBank/licence value |
| **transport collision** | `type` on drug/disease/phenotype | the file target reserves `type` for the record label; `designs/property_coverage.py` also excludes it from the measured property keys |
| **not stated in the sources** | phenotype `code`, `obsolete_terms`, `obsolete_xrefs` | the pinned releases state no value |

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
  disagree. The reference aggregation (`source_ids`, `source_urls`,
  `reference_ids`) is the clearest case: the source states nested arrays and the
  edge carries a flattened, deduplicated array.
- **A parser is a declared value operation.** The five CTD age buckets are not a
  source column. The qualifier (mean/average/geometric mean, median, range, or a
  bare point) selects exactly one bucket; the reproduction states the rule in
  `expression/age_bucket.py` and the deriving relation, and keeps the source's
  number and unit rather than converting it.
- **A transport collision, surfaced.** OptimusKG's drug property named `type`
  cannot be carried under this project's file transport, which reserves `type` for
  the record label — a concrete place where OptimusKG's flat property bag is not
  representable without a naming decision.
- **Transcription vs assertion, split.** To add a key under ekatlas you must state
  what it asserts. Much of the absent payload is pure carried data with no claim
  beyond "source X wrote it" — the reproduction records that split, which the
  original cannot.

## 5. Verdict

The reproduction is **structurally equivalent and range-parity 63%** (291 of 459
keys), with the remaining gap fully enumerated and reasoned. The 63% is the
ceiling of the keys the pinned releases state for these labels: the 150
CTD-event fields on the four PrimeKG-backed exposure families are not on those
rows, and the measured `type` key collides with the file transport. It is *not* a
byte-equivalent drop-in; what it *is*: the same canonicalization OptimusKG
applies, in both identity and relation space, carrying the reachable payload —
and, unlike OptimusKG, every equivalence, every parsed bucket and every absence
is a declared, judgeable claim.

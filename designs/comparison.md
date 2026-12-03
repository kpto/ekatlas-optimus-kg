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
| this reproduction, after the reachable-key build | 291 / 459 (63%) |
| this reproduction, after the CTD exposure wiring | 441 / 459 (96%) |
| this reproduction, after the Open Targets prefix partition | 444 / 459 (96%) |
| **this reproduction, after the DrugCentral concept payload** | **456 / 459 (99%)** |

Per label: gene **28/28**, drug 37/38, disease **18/18**, phenotype **18/19**, anatomy
6/6, GO ×3 6/6, exposure 4/4, pathway 3/3; edges — `disease_gene` 13/13,
`disease_phenotype` 14/14, `anatomy_gene` 5/5, GO-gene ×3 6/6,
**`exposure_gene`, `exposure_biological_process`,
`exposure_cellular_component`, `exposure_molecular_function`,
`exposure_exposure`, `exposure_disease` all 33/33**, `drug_gene` **8/8**,
`drug_disease` **9/9**, `drug_phenotype` **9/9**, `drug_biological_process`
**5/5**, `drug_drug` 5/6.

The five exposure families that previously came from PrimeKG edge rows now come
from the CTD exposure-event export, the same wiring the CTD `exposure_disease`
family already used: `exposure_gene` joins the CTD marker symbol to the Open
Targets approved symbol; the process / component / function families join the
CTD `phenotypeid` to the Gene Ontology class and bucket by the class's declared
namespace; `exposure_exposure` keeps the markers that are themselves named
stressors; and every one carries the 31 exposure-profile fields the CTD event
states. The move is what lifted the count from 291 to 441: the four
PrimeKG-backed families had only the 3 spine keys (rows that were interactions,
not exposure events), and now each carries the full 33.

The Open Targets disease register is another partition the reproduction had not
followed: the platform's `HP_*` rows are its phenotype branch and the `GO_*` rows
its process branch, so those records carry the platform's `code` and obsolete
keys (the HPO and GO OBO releases do not state them). Publishing the branches as
the declared relations `ot_disease_phenotype_branch` and `ot_disease_process_branch`
and binding them to the phenotype and biological-process records lifted the
phenotype from 9/19 to 12/19 and the graph from 441 to 444. All 1,858 HP ids and
483 GO ids already existed under the HPO and GO keys, so the legs add properties
and no records.

A second source-alignment pass corrected three legs the first pass left reading a
different file than the pipeline, without changing the coverage count: the
exposure-disease outcome now resolves through the **disease ontology's** stated
MeSH cross-references (not the Open Targets register's), so `exposure_disease`
carries `sources = [ctd, mondo]` and the disease record has a disease-ontology
label/definition/xrefs leg; the platform's **HP associations** (793,279 rows)
moved from `disease_gene` under `HP_` disease keys to `phenotype_gene`, lifting
that family from 13,778 to 805,736 rows with `sources = [open_targets]` alongside
`[disgenet]`; and the platform's **HP→HP parents** joined the HPO hierarchy on
`phenotype_phenotype` (`sources = [hp, open_targets]` on the shared pairs), while
`disease_disease` dropped its `HP`/`GO` child rows and the DisGeNET disease
crosswalk dropped the same namespaces (a curated disease whose UMLS reference
meets a phenotype, process or anatomy concept now keeps its native identifier).
The disease space grew from 44,134 to 44,753 records — the disease classes the
exposure resolution reaches that the register does not list, and the curated
diseases that no longer merge onto a phenotype key — and the graph's edges fell
from 21,471,448 to 21,433,395, almost entirely the `disease_gene` phenotype
associations moving to `phenotype_gene`. Coverage stayed at 456/459 (99%).

A third partition pass then matched the pipeline's **family boundaries**, not just
its files. The disease-phenotype, drug-indication and disease-register tables state
phenotype, process and anatomy concepts under the same columns, and the
reproduction now excludes those namespaces from the disease families at the points
the pipeline does: `ot_disease_phenotype_pairs` (467 `HP`-keyed pairs),
`ot_drug_disease_indications` and the namespace-filtered `drugcentral_drug_diseases`
(25,888 `HP`/`GO` targets), `ot_disease_disease_branch` (2,342 `HP_`/`GO_`/`UBERON_`
register ids) and `ot_disease_disease_parent_edges` (143 phenotype-parent rows,
dropped so every edge endpoint resolves rather than left dangling as the pipeline's
node filter leaves them). The disease record fell from 44,753 to 42,411 and the
graph from 21,433,395 to 21,406,897 edges, with zero `HP_`/`GO_`/`UBERON_` disease
endpoints; the dropped Open Targets `HP`/`GO` drug rows are covered by
`drug_phenotype`/`drug_biological_process` (3,677 and 62) and 22,456 of the 22,514
DrugCentral `HP` pairs by `drug_phenotype`. Coverage stayed at 456/459.

## 3. The gap, classified (each with its reason, not hidden)

| class | examples | reason |
| --- | --- | --- |
| **not derivable from the pinned source** | `drug_drug.interaction_description` | DrugCentral's `ddi` table states description text for a therapeutic-class/name pair, not for the parent-child molecule pair the DRG-DRG edge connects; the per-molecule description is a DrugBank/licence value |
| **transport collision** | `type` on drug/phenotype | the JSON Lines target reserves `type` for the record label, so the coverage count cannot see it; the **Parquet** target writes the component under `label` and carries the property — the drug molecule `type` (14,848 `Small molecule`, 963 `Antibody`, the rest) and the MedDRA phenotype `type` (`PT`/`LLT`). HPO and Open Targets HP phenotypes state no type, so it stays absent there rather than being filled with a constant |

The source-absent class that previously dominated the gap (the 30 CTD
exposure-event fields on each of the five PrimeKG-backed exposure families) is
empty now: those families read the CTD exposure events, so the fields populate.
The phenotype `code`, `obsolete_terms` and `obsolete_xrefs` left it too: the
Open Targets disease register's HP branch states them (the platform partitions
its disease ids by prefix), so the reproduction now reads that branch as the
declared `ot_disease_phenotype_branch` relation. The GO branch does the same for
the biological-process records.

The **licence-absent** class is empty too, and that is the finding that closed the
last range gap: the disease and phenotype `concept_ids`, `concept_names`,
`umls_cui`, `snomed_full_names`, `cui_semantic_type` and `snomed_concept_ids` are
not values that only a UMLS or SNOMED download supplies — DrugCentral's
`omop_relationship` table states them per clinical relationship, and OptimusKG
reads them from that leg and aggregates them per disease or phenotype id. The
reproduction now declares `drugcentral_disease_attributes` and
`drugcentral_phenotype_attributes` over the same table through the existing
crosswalks and binds the six keys on both records, lifting disease to **18/18**
and phenotype to **18/19** (the `type` transport key still eludes the count) and
the graph from 444 to **456 of 459**.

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
- **The "canonical relation" is arbitrary and now judgeable.** 33,168 pairs are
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
- **A family's source is a decision, not a detail.** The five exposure families
  were first read from PrimeKG, whose rows are *interactions* and carry no
  exposure-event fields; the reproduction now reads them from the CTD
  exposure-event export, the source that actually states the stressor-outcome
  observations, and declares each join that turns an event into a family: the
  marker symbol to the gene register, the stated phenotype to a Gene Ontology
  class bucketed by its namespace, and the marker identifier back to the stressor
  set. The join is a declared relation, so the plan shows how an exposure event
  becomes an edge, and the family's source is one reviewable premise rather than
  an accident of which file happened to have the endpoint.
- **A prefix partition is a declared relation.** The Open Targets disease
  register splits by identifier prefix — `HP_*` rows are its phenotype branch and
  `GO_*` rows its process branch — a rule OptimusKG applied in code. Here each
  branch is a declared `DerivedRelation` (`ot_disease_phenotype_branch`,
  `ot_disease_process_branch`) the phenotype and biological-process bindings read,
  so the three property keys the reproduction had recorded as source-absent turned
  out to be stated by the register all along. The same partition applies to the
  platform's **associations** and **parents**: `ot_disease_gene_associations` /
  `ot_phenotype_gene_associations` and `ot_disease_disease_parent_edges` /
  `ot_phenotype_parent_edges` split them by namespace, so the platform's `HP`
  associations become phenotype-gene edges and its `HP→HP` parents join the HPO
  hierarchy instead of trailing an `HP_` disease key through `disease_gene` and
  `disease_disease`.
- **A crosswalk source is a decision, and the first one was wrong.** The
  exposure-disease outcome was resolved through the Open Targets register's MeSH
  cross-references; the pipeline resolves it through the **disease ontology's**.
  The two mappings differ by thousands of MeSH ids, so the reproduction declares
  the ontology's crosswalk (`disease_mesh_identity`) and adds the ontology's
  record leg (`disease_mondo_terms`), with the `mondo` source tag. The lesson is
  the same as the exposure-family one: which file states an equivalence is a
  premise, not an implementation detail.
- **"Licence-absent" was a wrong reason.** The disease and phenotype concept and
  SNOMED keys had been recorded as absent because they live in UMLS and SNOMED.
  Following the source showed they are stated by DrugCentral's `omop_relationship`
  leg and simply aggregated per node id; the reproduction now declares that
  aggregation (`drugcentral_disease_attributes`, `drugcentral_phenotype_attributes`)
  and binds the six keys. A gap attributed to access was a gap in source-following.
- **A transport collision, surfaced.** OptimusKG's `type` property on drugs and
  phenotypes cannot be carried under this project's JSON Lines transport, which
  reserves `type` for the record label; the Parquet target labels the component
  separately and carries the value, so the property is present where the transport
  allows it — a concrete place where OptimusKG's flat property bag is not
  representable without a naming decision.
- **Transcription vs assertion, split.** To add a key under ekatlas you must state
  what it asserts. Much of the absent payload is pure carried data with no claim
  beyond "source X wrote it" — the reproduction records that split, which the
  original cannot.

## 5. Verdict

The reproduction is **structurally equivalent and range-parity 99%** (456 of 459
keys), with the remaining gap fully enumerated and reasoned. The four
PrimeKG-backed exposure families carried only the 3 spine keys; reading them from
the CTD exposure-event export — the source that states the exposure profile —
lifted the five families to **33/33** each, reading the Open Targets register's HP
and GO branches lifted the phenotype payload from 9/19 to 12/19, and reading
DrugCentral's concept leg lifted disease to 18/18 and phenotype to 18/19.
What remains is the drug and phenotype `type` the JSON Lines transport reserves
(both carried in Parquet) and one DrugCentral class-level description.
A second source-alignment pass put three more families on the file the pipeline
reads — the disease-ontology crosswalk for `exposure_disease`, the platform's HP
associations for `phenotype_gene`, the platform's HP→HP parents for
`phenotype_phenotype` — without moving the coverage count: the two files state
different equivalences and different rows, and the graph now says which one each
family reads. A third pass matched the pipeline's identifier-namespace partition
of the disease families — the disease record, `disease_phenotype` and
`drug_disease` now read the same tables *and* the same scope — so the family
boundaries, not only the sources, are the same.
It is *not* a byte-equivalent drop-in; what it *is*: the same canonicalization
OptimusKG applies, in both identity and relation space, carrying the reachable
payload — and, unlike OptimusKG, every equivalence, every parsed bucket and every
absence is a declared, judgeable claim.

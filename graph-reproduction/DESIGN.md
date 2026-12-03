# Design C — the reproduction: the canonicalization

`graph-reproduction/` is the reproduction of **OptimusKG**. Variant A keeps
OptimusKG's schema but leaves identity fragmented across sources; variant B
commits to one use. This variant does what OptimusKG actually *is* — it
**canonicalizes** the sources into one identity, relation and schema space — and
declares the equivalences that do it. It is a real, gated ekatlas project; this
file is its argument and its evidence.

## The argument

**Purpose.** Make the assertions of the pinned biomedical sources jointly
addressable in one identity, relation and schema space — one key per entity, at
most one edge per pair, one schema per property — so a cross-source question can
be asked and counted without re-harmonizing the sources; the equivalences this
applies are declared and judgeable.

**Claims.**
- Every node is a controlled identifier from a Biolink-namespaced vocabulary, or
  it is absent from the graph.
- Entities are keyed in one identity space: a gene by its Ensembl identifier
  where a declared crosswalk places it there, a disease by its Open Targets
  disease identifier where one does.
- Every edge is one per ordered endpoint pair and label: where several sources
  assert the same pair the edge carries the lowest-priority representative
  relation, the union of the contributing sources, every retained
  source-relation assertion, and a flag when two mutually-exclusive relations are
  present.

**Limitations.**
- An equivalence is a claim, not a fact: a merge can be wrong, and an omission
  can be wrong.
- Unmapped identifiers stay in their native space; a gene or disease the declared
  crosswalks do not cover keeps its source identifier, so its connections do not
  join the canonical ones.
- The canonical relation is one representative: where sources assert the same
  connection differently the edge keeps one relation, and a disagreement is
  flagged rather than adjudicated.
- A connection is not a mechanism and not a cause; agreement between sources is
  not confirmation, and a missing path means no source asserted a connection.
- The graph is human-context only and covers the pinned releases only.

## Why the purpose is canonicalization

Strip the data — which belongs to the sources — and OptimusKG's only content is
the **equivalence structure** it applies: many sources' entities to one identity
space, many relations to one relation space, many fields to one schema, with
provenance kept. Its "knowledge" is exactly those equivalences. So a reproduction
is not a copy of the data; it is a reproduction of the canonicalization, and the
graph is *equivalent* when it realises the same merges. The one thing that makes
this variant OptimusKG-equivalent rather than another schema-over-sources is that
the equivalences are **declared as their own relations, with a claim and a
limitation**, instead of hidden as a deterministic rule. In variant A a DisGeNET
gene (NCBI) and an Open Targets gene (Ensembl) are two nodes; here they are one,
because a declared relation says the two accessions denote the same gene — and a
reviewer can judge that claim.

## The declared equivalences

Each equivalence is a `DerivedRelation` with a `Purpose`, a `Claim` and a
`Limitation`.

### Gene identity — `gene_identity`

An inner join of the HGNC approved-gene register (`Approved symbol`,
`NCBI Gene ID`) with the Open Targets targets (`approvedSymbol`, `id` = Ensembl)
on the symbol, yielding `(ncbi_id, ensembl_id)`. **Claim:** an HGNC approved
symbol and an Open Targets approvedSymbol that agree denote one gene.
**Limitation:** symbol equality is the only evidence; it may merge distinct loci
or drop genes whose symbol changed. Measured over the pinned releases: 41,716
pairs covering 39,241 NCBI ids and 41,716 Ensembl ids; 449 NCBI ids map to more
than one Ensembl id (up to 27), and no Ensembl id maps to more than one NCBI id.

### Disease identity — `disease_identity` (UMLS) and `disease_mesh_identity` (MeSH)

Open Targets disease `dbXRefs` are expanded to one row per cross-reference and
filtered to the UMLS ones, yielding `(umls_id, disease_id)`. **Claim:** a stated
cross-reference is an identity statement: that identifier denotes that disease.
**Limitation:** it is only as complete and as correct as the release's
cross-references. Measured: 16,214 rows covering 15,561 of 38,959 Open Targets
diseases and 15,406 distinct UMLS ids; 791 UMLS ids map to more than one Open
Targets disease id. A second declared crosswalk, `disease_mesh_identity`, does the
same for the MeSH references (7,731 rows over 6,428 diseases) so a CTD outcome
can join the canonical disease space.

### Phenotype identity — `phenotype_identity`

HPO terms' cross-references are expanded and filtered to the UMLS ones, yielding
`(umls_id, hp_id)`. **Claim:** a UMLS cross-reference the HPO states for a term
is an identity statement: that concept denotes that phenotype. **Limitation:** it
is only as complete and as correct as the release's cross-references. Measured:
11,504 HPO terms carry a UMLS cross-reference, so a source phenotype keyed by a
UMLS id meets the HPO term it denotes.

## Applying the equivalences (the rebinding)

The crosswalks are applied in declared relations before binding, so no adapter
joins or translates and no binding hides a match:

- **`hgnc_canonical`** joins the register to `gene_identity` and keys each
  approved gene by its Ensembl id, or its NCBI id where the crosswalk resolves
  none. The gene node binding reads it, so register genes merge with the Open
  Targets targets they denote.
- **`disgenet_canonical`** resolves each curated association's gene (a private
  stage) and its disease through the crosswalks; the DisGeNET gene node, disease
  node and DIS-GEN edge read it, so a DisGeNET edge and an Open Targets edge meet
  on the same gene and disease nodes.
- **`disgenet_phenotype_canonical`** resolves each gene-phenotype row's phenotype
  through the HPO crosswalk; the DisGeNET phenotype node and the PHE-GEN edge read
  it, so a source phenotype merges with the HPO term it denotes.
- **`ctd_canonical`** resolves each CTD exposure event's outcome through the MeSH
  crosswalk; the CTD disease node and the EXP-DIS edge read it.
- **`ctd_age_buckets`** reads each canonical exposure event's stated age as the
  one bucket its qualifier and value shape name: a mean, average or geometric
  mean; a median; a bounded range; an open comparison bound; or a bare
  unqualified point. It keeps the source's number and unit and leaves every
  bucket absent when the event states no time unit or an unnamed qualifier. The
  EXP-DIS edge reads it.
- **`drugcentral_unii_identifiers`** reads the `UNII` identifier each
  ChEMBL-keyed structure states, so the drug record carries the FDA Unique
  Ingredient Identifier without treating another namespace as if it were one.
- **`drugcentral_drug_diseases`** and **`drugcentral_drug_phenotypes`** resolve
  each DrugCentral `omop_relationship` row's structure to its ChEMBL identifier
  and its UMLS concept through the declared disease or phenotype crosswalk; they
  publish the contraindication, indication and off-label relationships as
  drug-disease and drug-phenotype rows carrying the archive's structure and
  relationship identifiers.
- **`drugcentral_disease_attributes`** and **`drugcentral_phenotype_attributes`**
  resolve each `omop_relationship` row's concept through the same disease or
  phenotype crosswalk and collapse the archive's per-relationship vocabulary to
  one row per canonical node: the UMLS concept numbers and names and the SNOMED
  identifiers and names as sorted distinct lists, and the UMLS concept identifier
  and semantic type as the smallest stated value. The disease and phenotype node
  bindings read them, so those records carry the concept vocabulary the archive
  states for the disease or phenotype.
- **`ctd_exposure_gene`** reads each exposure event whose measured marker symbol
  equals an Open Targets approved symbol, with the gene keyed by its Ensembl
  identifier; **`ctd_go_terms`** reads each exposure event whose stated phenotype
  is a Gene Ontology class, carrying the class's namespace so the process,
  component and function records can each be selected; and
  **`ctd_exposure_exposure`** reads each exposure event whose measured marker is
  itself a stressor the file names. The exposure-gene, exposure-GO and
  exposure-exposure edges read them, so the five exposure families read the
  exposure-event source rather than a gene-interaction source.
- **`prime_kg_protein_pairs`** resolves the PrimeKG protein-interaction endpoints
  through the gene crosswalk; the two PrimeKG gene node bindings and the GEN-GEN
  edge read it.
- **`ot_disease_phenotype_branch`** and **`ot_disease_process_branch`** read the
  Open Targets disease register's HP and GO branches, restoring the canonical
  colon, so the phenotype and biological-process records carry the platform's
  `code` and obsolete keys.

## The relation-space invariant

OptimusKG asserts **one edge per ordered endpoint pair and label**. That is
applied by a project-local step (`modules/relation_collapse.py`), not a post-build
script and not the shipped merge planner (which can only take a per-column
minimum and cannot union). For every edge family the step groups the binding rows
by `(source_build_key, target_build_key)` and publishes:

- `relation` — the representative chosen by the recovered **priority** (lowest
  wins, ties broken alphabetically): `INDICATION`, `SYNERGISTIC_INTERACTION`,
  every drug-action term, the generic `IS_A`/`INTERACTS_WITH`/`ASSOCIATED_WITH`/
  `LINKED_TO` and the present/absent expression, phenotype and adverse-effect
  relations at 1; `CONTRAINDICATION` 2; `OFF_LABEL_USE` 3; `PARENT` 10,
  `ENZYME` 10, `TRANSPORTER` 11, `CARRIER` 12, `TARGET` 13; every other relation
  100.
- `sources` — the **union** of the contributing source names.
- `relation_assertions` — every `source|relation` statement kept.
- `relation_conflict` — true when two or more members of one **mutually-exclusive
  group** are present: `{INDICATION, CONTRAINDICATION, OFF_LABEL_USE}`,
  `{PHENOTYPE_PRESENT, PHENOTYPE_ABSENT}`, `{EXPRESSION_PRESENT,
  EXPRESSION_ABSENT}`, `{AGONIST, ANTAGONIST, INVERSE_AGONIST}`,
  `{ACTIVATOR, INHIBITOR}`, and the positive/negative modulator groups.

The table and the groups are the operation's declared definition: they live in the
module and are passed into the plan, so `ekatlas workflow` shows the rule. The
representative is one of several assertions, not a verdict; that is the graph's
stated limitation, not a hidden deduplication.

## What stays native (the shortfall the limitations state)

- A DisGeNET disease id the UMLS crosswalk does not cover keeps its UMLS
  identifier; of 11,181 DisGeNET disease ids, 6,006 (54%) resolve, and 54,510 of
  84,038 rows resolve to an Open Targets disease id.
- A PrimeKG Entrez gene the symbol crosswalk does not cover keeps its Entrez
  identifier (18,171 of 18,354 protein endpoints resolve). The CTD
  marker-to-gene join is an inner join, so an exposure event whose marker symbol
  the gene register does not state supplies no exposure-gene edge rather than a
  fabricated identifier.
- A CTD outcome the MeSH crosswalk does not cover supplies no canonical node
  (7,954 of the 8,141 disease-bearing CTD rows resolve).
- A DisGeNET phenotype the HPO crosswalk does not cover keeps its UMLS
  identifier; of the file's phenotype rows, the ones whose UMLS id an HPO term
  states resolve to that HPO term, and the rest stay UMLS-keyed.
- **Drugs are not crosswalked.** Open Targets molecules are keyed by ChEMBL and
  the OnSIDES ingredients by RxNorm. An RxNorm → ChEMBL equivalence *is*
  derivable from DrugCentral's `identifier` table (its `RXNORM` and `CHEMBL_ID`
  rows share a `struct_id`; the dump holds 3,525 RxNorm and 7,129 ChEMBL ids), and
  Open Targets molecule `crossReferences` states DrugBank (7,591) and ChEBI but
  not RxNorm. The decoder now reads the table for descriptors, UNII and clinical
  relationships, but no RxNorm → ChEMBL equivalence is declared here, so a drug
  asserted by both sources still remains two records; the equivalence is a
  separate identity decision, not a side effect of decoding.
- Phenotypes that are not HPO-cross-referenced, and every MedDRA effect from
  OnSIDES, remain in their own vocabulary.

## The property payload

Every record carries the schema the sources state, one schema per property. Nodes
carry the contributing `sources`; the Open Targets target fields on genes
(symbol, biotype, transcript ids, canonical exons, alternative genes, function
descriptions, transcription start site, genomic location, canonical transcript,
the synonym groups, subcellular locations, target class, chemical probes,
homologues, tractability, safety liabilities, constraint scores, the
target-enabling package, associated proteins, obsolete symbols and names, xrefs
and the hallmark attributes and cancer hallmarks — projected from the source's
nested structures), the Open Targets disease fields
(description, code, xrefs, the four synonym groups, obsolete terms and xrefs,
therapeutic areas) and the Open Targets molecule fields (InChI key, type,
synonyms, description, SMILES, black-box warning, approval year, clinical phase,
withdrawal, approval, trade names); the OBO `definition`, `xrefs`, `synonyms` and
namespace on the anatomy, biological-process, cellular-component and
molecular-function records; the HPO description, xrefs, ontology and the four
synonym groups on phenotypes; the Reactome species on pathways; and the CTD
source categories and details on exposures. The drug record adds the DrugCentral
structural descriptors (Chemical Development id, formula, molecular weight,
calculated log P, ALOGPS, CAS number, topological polar surface area, the
Lipinski result, number of formulations, MeSH definition, the stereochemistry and
the carbon/halogen/rotatable-bond/heteroatom counts, InChI, render colour, the
FDA-label flag and the structure status), read from the PostgreSQL dump by a
project-local decoder and keyed by ChEMBL through a declared relation. The
disease and phenotype records add the UMLS concept identifiers, concept names,
SNOMED identifiers and names and UMLS semantic types the archive's clinical
relationships state for the concept, collapsed to one value per canonical node
through the declared crosswalks. Edges carry
the recovered
`undirected` direction; the CTD exposure-event evidence (receptors, smoking
status, the five age buckets, sexes, races, methods, detection limit and unit,
frequency, medium, assay notes, study countries, states, cities, event and
outcome notes, references, study titles, enrollment years, study factors) on
`exposure_disease` and, through the CTD-sourced exposure relations, on
`exposure_gene`, `exposure_biological_process`, `exposure_cellular_component`,
`exposure_molecular_function` and `exposure_exposure`; the DisGeNET
(specificity, pleiotropy, evidence index, score, years, PMIDs, SNPs) and Open
Targets (evidence score and count) evidence on `disease_gene` and
`phenotype_gene`; the GO evidence, gene product and ECO id on the three gene-GO
families; the Bgee call quality and rank on `anatomy_gene`; the clinical phase
and reference ids on `drug_disease`, `drug_phenotype` and
`drug_biological_process`; the DrugCentral structure and relationship ids on
`drug_disease` and `drug_phenotype`; the mechanism text and the source ids and
URLs on `drug_gene`; and the UNII where the identifier table states it on `drug`.
A property a source does not state is left absent, never filled with a null or a
constant.

The Open Targets disease register is partitioned by identifier prefix, as the
platform states it: the `HP_*` rows are the phenotype branch and the `GO_*` rows
the process branch, published as the declared relations
**`ot_disease_phenotype_branch`** and **`ot_disease_process_branch`** (both
restoring the canonical colon). The phenotype and biological-process node
bindings read them, so those records carry the platform's `code` and obsolete
keys, which the HPO and GO OBO releases do not state. A phenotype `type` is the
classification the MedDRA vocabulary states (`PT` or `LLT`) where the record is a
MedDRA term; neither the HPO release nor the Open Targets HP branch states a
phenotype type, so it stays absent there. The `type` value is representable only
in the Parquet target, whose node table carries the component under `label`; the
JSON Lines target reserves `type` for that label.

The age buckets are a declared value operation, not a source column: `age`,
`ageunitsofmeasurement` and `agequalifier` are decoded by the CTD adapter, and
`ctd_age_buckets` applies the rule that an event's value belongs to exactly one
of mean, median, bounded range, open range or point. The qualifier spellings and
the bounds are stated in `expression/age_bucket.py` and the emitter. The parser
does not convert units; a value stated in days and one stated in years remain
different magnitudes even when both fall in the same bucket.

## Targets (the consumers)

The purpose names who reads the graph, and each reader gets one output:

- a researcher or agent who diffs connections reads the **JSON Lines file**
  (`graph.jsonl`);
- a columnar consumer — an analytics query or a notebook that scans node and edge
  tables — reads two flat **Parquet** tables (`graph_nodes.parquet`,
  `graph_edges.parquet`), written by a project-local planner/executor over the
  same records;
- a consumer that walks a path reads the **largest connected component**
  (`lcc_nodes.parquet`, `lcc_edges.parquet`), written by a project-local pass that
  treats every edge as undirected and keeps the component with the most nodes.
  This is a reachability statement about the pinned releases, not a claim that the
  excluded islands are wrong; they remain in the full graph.

## Evidence produced

Every declared node type produces one record per build key, every edge family is
one row per ordered endpoint pair, and every edge endpoint resolves to a node of
its declared type. The build writes the canonical space to `graph.jsonl`
(279,036 nodes, 21,471,448 edges), carrying 456 of 459 OptimusKG property keys
(99%, up from 74/459): `property_coverage.py` reports it per label, the five
exposure families read from the CTD exposure events each carry the full 33/33,
the phenotype record carries the Open Targets HP branch's `code` and obsolete
keys, and the disease and phenotype records carry the UMLS and SNOMED concept
vocabulary DrugCentral states. The remaining 3 keys are the transport-reserved
`type` on the drug and phenotype records (2) and the DrugCentral class-level
`interaction_description` (1). The drug and phenotype
`type` values are carried in the Parquet target, which labels the component under
`label`: the drug molecule `type` and the MedDRA phenotype `type` (`PT`/`LLT`)
are present there, while the JSON Lines target reserves `type` for the node
label.

```text
$ uv run pytest -q                          # 10 passed
$ uv run pyright                            # 0 errors, 0 warnings
$ uv run ekatlas check --project project    # Nodes (10), Edges (27), no review notes
$ uv run ekatlas run --project project      # 279,036 nodes, 21,471,448 edges
$ uv run --directory graph-reproduction python ../designs/verify_evidence.py .
RESULT: PASS (0 unresolved endpoints; 10/10 node types records == distinct;
             0 rows beyond one-per-pair on all 27 families)
```

The identity canonicalization is visible in the artifact: the gene space collapses
to Ensembl (gene records fell from 122,695 to 83,454 when the NCBI- and
Entrez-keyed rows merged onto the Ensembl nodes their symbols denote), the disease
space to the Open Targets disease id (50,636 → 44,134), and the phenotype space to
HPO (40,698 → 40,271 when UMLS-keyed source phenotypes merged onto the HPO terms
their xrefs state). The relation-space invariant is visible too: `disease_gene`
has **10,614,738 rows for 10,614,738 distinct pairs** (down from 10,654,231 rows
for 10,614,738 pairs), and the 39,493 pairs both sources assert each collapse to
one edge, for example `HP_0001250::DIS-GEN::ENSG00000136531` with
`relation = ASSOCIATED_WITH`, `sources = [disgenet, open_targets]` and
`relation_assertions = [disgenet|ASSOCIATED_WITH, open_targets|ASSOCIATED_WITH]`.
The conflict flag works where a source contradicts itself: two `drug_gene` pairs
keep `AGONIST` as the representative and set `relation_conflict = true` for the
`AGONIST`/`ANTAGONIST` group.

Five project-local decoders read the formats the bundled reader cannot (OBO-graph
JSON, the PrimeKG quoted edge list, the headerless Reactome text, the commented
CTD CSV and the DrugCentral PostgreSQL dump); two project-local value operations
normalise a source identifier (`trim_text`) and recover a GO CURIE from an
unpadded term number (`go_curie`); one project-local relation operation
aggregates the archive's concept attributes per canonical node; and one
project-local planner/executor pair applies the relation-space collapse. No
adapter joins, filters for a domain reason, or translates an identifier.

### What is not done

The drug identity crosswalk is the one equivalence left unapplied. An
RxNorm → ChEMBL mapping is derivable from DrugCentral's `identifier` table (its
`RXNORM` and `CHEMBL_ID` rows share a `struct_id`; measured 3,525 RxNorm and 7,129
ChEMBL ids) and Open Targets molecule `crossReferences` states DrugBank (7,591)
and ChEBI but not RxNorm. The dump's decoder now exists (it reads the structures
and identifier blocks), so the equivalence can be declared next; until then a drug
asserted by both Open Targets and OnSIDES remains two records, and none is
fabricated. The DrugCentral descriptors the decoder reads *are* declared and bound
to the drug record, keyed by ChEMBL.

The remaining 3 property keys are absent for one of two reasons, not because
they were dropped. Two are a transport collision: `type` on the drug and
phenotype records is reserved by the JSON Lines target for the node label, so the
coverage count cannot see it; the value itself is carried in the Parquet target,
which labels the component under `label` and holds the drug molecule `type` and
the MedDRA phenotype `type` (14,848 `Small molecule`, 963 `Antibody` and the
rest; `PT`/`LLT`). HPO and Open Targets HP phenotypes state no type, so it stays
absent there rather than being filled with a constant. One is not stated: the
DrugCentral class-level `interaction_description` describes a
therapeutic-class/name pair, not the parent-child molecule pair the DRG-DRG edge
connects.

Two earlier absences are withdrawn. The disease and phenotype concept and SNOMED
keys are no longer licence-absent: the archive's `omop_relationship` leg states
them per clinical relationship, so `drugcentral_disease_attributes` and
`drugcentral_phenotype_attributes` aggregate them per canonical node through the
declared crosswalks and the disease and phenotype bindings carry them — disease
18/18 and phenotype 18/19. The reach is the crosswalks': of the archive's 2,612
distinct stated UMLS concepts (42,307 relationships), 1,402 resolve through either
crosswalk (1,274 through the disease crosswalk, 744 through the phenotype one), so
1,428 disease and 753 phenotype records carry the keys, and 1,210 concepts (46%)
are in neither crosswalk and supply no record — the same unresolved-id shortfall
the crosswalks already state. And the CTD exposure-event fields are no longer
absent: the five exposure families read the CTD events, so each carries the full
33 keys. The Open Targets HP branch supplied the phenotype `code` and obsolete
keys that the HPO release does not state, so the previous "source states no value"
note for them is withdrawn too.

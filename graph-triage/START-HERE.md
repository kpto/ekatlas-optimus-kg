# Start here: the design record

This is the model a cold reader reads before the code. The directory briefs and
the declarations assume it.

## 1. Why does this graph exist?

- It supports one decision: for a drug-disease pair, which independent sources
  assert an indication, a contraindication or an off-label use, and with what
  support, so the analyst can choose what to investigate first.
- For a translational/pharmacology analyst building a shortlist of drug-disease
  hypotheses.
- It is explicitly **not** clinical guidance, and it does not adjudicate a
  disagreement between sources; it reports it.

## 2. What exists?

- Four record kinds (nodes): drug, disease, gene, phenotype.
- Five edge families: DRG-DIS (drug-disease assertion), DRG-GEN (drug-gene
  mechanism), DRG-PHE (drug-phenotype adverse reaction), DIS-GEN and PHE-GEN
  (genetic and phenotype support).
- One drug-disease assertion is one claim about one drug and one disease from one
  source; sources are kept apart until they are compared, so a conflict
  (indication against contraindication) is visible rather than merged.
- Identity is the controlled accession: ChEMBL/DrugBank/RxNorm for drugs, MONDO
  for diseases, Ensembl for genes, HPO/MedDRA for phenotypes.
- A consumer may not infer that an indication is a clinical recommendation, that a
  score is comparable across sources, or that an absent source is evidence of
  absence.
- Reference vocabularies are identity sources, not free-text values.

## 3. What supplies them?

- Domain relations: DisGeNET `disgenet_associations` (gene-disease and
  gene-phenotype evidence, split by DisGeNET's disease/phenotype class into
  `disgenet_disease_associations` and `disgenet_phenotype_associations`); Open
  Targets `open_targets_drugs`, `open_targets_indications`,
  `open_targets_mechanisms`, `open_targets_targets`; OnSIDES
  `onsides_adverse_effects`, `onsides_ingredients`, `onsides_terms`.
- Each relation states one row per its grain and one identity; an adapter decodes
  only and preserves grain, identity and absence. The OnSIDES zip is decoded by a
  project-local adapter; the nested Open Targets parquet is read by the bundled
  reader and expanded in declared derived relations.
- DrugCentral remains absent pending licence and ingest; the one-source
  drug-disease spine states that as a limitation.
- Value calculations: none; the mechanism collapse is a project relation
  operation, and no score is recomputed.
- Thresholds: none. Where a source supplies a score it is kept as that source's
  own; no cross-source comparison is made.
- A blank value is absent, not a reading.

## 4. How does each relation fulfil each record?

- gene record: `disgenet_associations` (NCBI key) and `open_targets_targets`
  (Ensembl key).
- disease record: `disgenet_disease_associations` (UMLS key) and
  `drug_indications` (the ontology key Open Targets states).
- drug record: `open_targets_drugs` (ChEMBL key) and `onsides_ingredients`
  (RxNorm ingredient key).
- phenotype record: `disgenet_phenotype_associations` (UMLS key) and
  `adverse_effect_terms` (MedDRA key).
- DIS-GEN support edge: `disgenet_disease_associations`.
- PHE-GEN support edge: `disgenet_phenotype_associations`.
- DRG-DIS assertion edge: `drug_indications` with the INDICATION relation.
- DRG-GEN mechanism edge: `drug_mechanisms`, one representative action type per
  pair, with the assertions and conflict flag recorded.
- DRG-PHE safety edge: `onsides_adverse_effects` with the ADVERSE_DRUG_REACTION
  relation.

## 5. What is built?

- All four record kinds and all five edge families produce rows over DisGeNET,
  Open Targets and OnSIDES.
- Run `uv run pytest`, `uv run pyright` and
  `uv run ekatlas check --project project`.

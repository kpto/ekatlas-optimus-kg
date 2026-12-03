# Start here: the design record

This is the model a cold reader reads before the code. The directory briefs and
the declarations assume it.

## 1. Why does this graph exist?

- It makes the assertions of the pinned biomedical sources jointly addressable in
  one identity, relation and schema space, so a cross-source question can be
  asked and counted without re-harmonizing the sources.
- For anyone with a cross-source question (join DisGeNET to Open Targets, Bgee to
  a pathway, CTD to a gene), and for a reviewer who must judge the
  canonicalization it applies.
- It is explicitly **not** for clinical decisions, causal or mechanistic claims,
  or claims about the completeness of biology. Its entire epistemic weight sits
  in the equivalences it declares: a merge can be wrong, so the merges are
  claims, not facts.

## 2. What exists?

- Ten record kinds (nodes): gene, disease, drug, phenotype, anatomy, exposure,
  biological process, cellular component, molecular function, pathway.
- Twenty-seven edge families, one per ordered endpoint pair and label: DIS-GEN,
  ANA-GEN, DRG-DRG, PHE-GEN, GEN-GEN, DIS-PHE, BPO-GEN, DRG-DIS, MFN-GEN, DRG-PHE,
  PWY-GEN, BPO-BPO, DIS-DIS, CCO-GEN, DRG-GEN, PHE-PHE, MFN-MFN, PWY-PWY, EXP-GEN,
  EXP-DIS, EXP-EXP, EXP-BPO, ANA-ANA, CCO-CCO, EXP-MFN, EXP-CCO, DRG-BPO.
- One node asserts one controlled entity, keyed in one identity space: a gene by
  its Ensembl identifier where a declared crosswalk places it there, a disease by
  the Open Targets disease identifier where its UMLS reference resolves one and by
  the disease ontology class where its MeSH reference does.
- One edge asserts one collapsed connection, one per ordered endpoint pair and
  label: `relation` is the lowest-priority representative, `sources` is the union
  of the contributing sources, `relation_assertions` retains every
  `source|relation` statement, and `relation_conflict` flags two mutually
  exclusive relations. The collapse is a declared step, not a hidden
  deduplication.
- Identity is the controlled accession: Ensembl for genes, the Open Targets
  disease id or the disease ontology class for diseases, ChEMBL/DrugBank/RxNorm
  for drugs, HPO/MedDRA for phenotypes, UBERON/CL for anatomy, MeSH for
  exposures, GO for the three GO namespaces, and Reactome `R-HSA-*` for pathways.
  The gene and disease spaces are unified by **declared crosswalks**, not by a
  name.
- A consumer may not infer causality, mechanism, direction, that a missing
  connection is a non-relationship, or that an identity merge is a fact.
- Reference vocabularies are identity sources for records, not free-text values. A
  bare code a consumer must interpret is a shortfall.

## 3. What supplies them?

- Domain relations: HGNC `gene_names` (the identity backbone), Open Targets
  `target`/`disease`/`molecule`/`indication`/`mechanism_of_action`/
  `association_by_overall_indirect`, DisGeNET, Bgee expression calls, CTD exposure
  events, OnSIDES adverse effects, and Reactome pathways.
- Each relation states one row per its grain and one identity. An adapter decodes
  only: it preserves the source's grain, identity and absence, and does not join,
  filter for a domain reason, translate an identifier or change the grain.
- The equivalences are declared relations: `gene_identity` (symbol agreement to
  `(ncbi_id, ensembl_id)`), `disease_identity` (UMLS xref to
  `(umls_id, disease_id)`), `disease_mesh_identity` (the disease ontology's MeSH
  xref to `(mesh_id, disease_id)`) and `phenotype_identity` (HPO term UMLS xref to
  `(umls_id, hp_id)`). Each carries its own claim and limitation, and is applied
  by a declared relation
  (`hgnc_canonical`, `disgenet_canonical`, `ctd_canonical`,
  `disgenet_phenotype_canonical`, `prime_kg_protein_pairs`) before binding.
- Formats needing a project-local adapter: OBO-graph JSON (`go`, `hp`, `uberon`),
  the disease-ontology OBO-graph JSON (`mondo`), the PrimeKG quoted edge list, the
  headerless Reactome text, and the commented CTD CSV.
- Value calculations: project-local operations normalise a source identifier
  (`trim_text`, because some sources store an identifier in a fixed-width field),
  flatten a nested reference list (`flatten_items`), classify a stated age
  (`age_bucket`) and resolve a clinical relationship name
  (`clinical_relationship`). A project-local step collapses each edge family to one
  edge per pair.
- Thresholds: none in the first slice; where a source supplies a score it is the
  source's own and is not compared (the graph states the direction where it does).
- A blank value is absent, not a reading.

## 4. How does each relation fulfil each record?

- The gene record: `hgnc_canonical` covers every approved gene keyed by its
  canonical identifier; the Open Targets targets, DisGeNET, Bgee and PrimeKG
  relations add the genes they name, keyed the same way where a crosswalk
  resolves them and by their own identifier otherwise.
- The disease record: the Open Targets diseases are keyed by their Open Targets
  id; `disgenet_canonical` and `ctd_canonical` add the diseases those sources
  name, keyed canonically where the crosswalks resolve them.
- The DIS-GEN edge: `disgenet_canonical` and the Open Targets associations both
  supply disease-to-gene edges keyed by the canonical identifiers, then the
  collapse folds each shared pair into one edge; the PHE-GEN edge reads
  `disgenet_phenotype_canonical` so a source phenotype meets the HPO record.
- Further fulfilments (drug and the remaining edge families) are staged; see
  `DESIGN.md`.

## 5. What is the first slice?

- The canonicalization itself: the two crosswalk relations, the canonical gene
  and disease record space, and the DIS-GEN family where a DisGeNET edge and an
  Open Targets edge share their nodes.
- Run `uv run pytest`, `uv run pyright` and
  `uv run ekatlas check --project project`.

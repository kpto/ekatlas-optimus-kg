# Start here: the design record

This is the model a cold reader reads before the code. The directory briefs and
the declarations assume it.

## 1. Why does this graph exist?

- It supports one decision: given an entity in the graph, which entities in other
  biomedical domains is it connected to, and on whose evidence.
- For a researcher, or an agent, assembling cross-domain hypotheses that no single
  source supports alone.
- It is explicitly **not** for clinical decisions, causal or mechanistic claims, or
  claims about the completeness of biology.

## 2. What exists?

- Ten record kinds (nodes): gene, disease, drug, phenotype, anatomy, exposure,
  biological process, cellular component, molecular function, pathway.
- Twenty-seven edge families, one per ordered endpoint pair and label: DIS-GEN,
  ANA-GEN, DRG-DRG, PHE-GEN, GEN-GEN, DIS-PHE, BPO-GEN, DRG-DIS, MFN-GEN, DRG-PHE,
  PWY-GEN, BPO-BPO, DIS-DIS, CCO-GEN, DRG-GEN, PHE-PHE, MFN-MFN, PWY-PWY, EXP-GEN,
  EXP-DIS, EXP-EXP, EXP-BPO, ANA-ANA, CCO-CCO, EXP-MFN, EXP-CCO, DRG-BPO.
- One node asserts one controlled entity. One edge asserts one collapsed
  connection, at most one per endpoint pair and label, and carries the source
  assertions it was collapsed from as evidence.
- Identity is the controlled accession: Ensembl for genes, MONDO-preferred for
  diseases, ChEMBL/DrugBank/RxNorm for drugs, HPO/MedDRA for phenotypes,
  UBERON/CL for anatomy, MeSH for exposures, GO for the three GO namespaces, and
  Reactome `R-HSA-*` for pathways.
- A consumer may not infer causality, mechanism, direction, or that a missing
  connection is a non-relationship.
- Reference vocabularies are identity sources for records, not free-text values. A
  bare code a consumer must interpret is a shortfall.

## 3. What supplies them?

- Domain relations: HGNC `gene_names` (the identity backbone and first slice),
  MONDO, DOID, Orphanet, HPO, UBERON and GO (ontology terms and hierarchy), Open
  Targets `target`/`disease`/`molecule`/`indication`/`mechanism_of_action`/
  `association_by_overall_indirect`, DisGeNET, Bgee expression calls, CTD exposure
  events, OnSIDES adverse effects, and Reactome pathways.
- Each relation states one row per its grain and one identity. An adapter decodes
  only: it preserves the source's grain, identity and absence, and does not join,
  filter for a domain reason, translate an identifier or change the grain.
- Formats needing a project-local adapter: OBO-graph JSON (`go`, `hp`, `mondo`,
  `uberon`), RDF/XML OWL (`doid`, `orphanet`; `biolink` is Turtle), a PostgreSQL
  dump (`drugcentral`), and a zip (`onsides`). Gzipped TSV/CSV are read by the
  bundled csv reader incidentally and that reliance is flagged, not assumed.
- Value calculations: none yet; the first slice writes no derived value.
- Thresholds: none in the first slice; where a source supplies a score it is the
  source's own and is not compared (the graph states the direction where it does).
- A blank value is absent, not a reading.

## 4. How does each relation fulfil each record?

- The gene record: the `gene_names` relation (HGNC) and the `disgenet_associations`
  relation, both keyed by the NCBI identifier, covering every approved gene and
  every gene DisGeNET names; a row with a blank identifier supplies no node.
- The disease record: the `disgenet_associations` relation, keyed by the UMLS
  identifier, covering every disease the file names.
- The DIS-GEN edge: the `disgenet_associations` relation supplies the
  disease-to-gene edge, keyed by both identifiers, relation `ASSOCIATED_WITH`.
- Further fulfilments (drug, phenotype and the remaining edge families) are
  staged; see `DESIGN.md`.

## 5. What is the first slice?

- A real cross-domain family: the gene and disease records and the DIS-GEN edge,
  built from HGNC and DisGeNET, plus the declared full record inventory.
- Run `uv run pytest`, `uv run pyright` and
  `uv run ekatlas check --project project`.

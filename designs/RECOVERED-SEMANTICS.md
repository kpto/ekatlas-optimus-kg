# Recovered semantics of OptimusKG

This is the shared recovery layer both designs stand on. It is the meaning the
two graphs assert, recovered from four evidence layers:

1. **What OptimusKG claims about itself** — `reference/optimuskg/paper/optimuskg.md`,
   `docs/graph-schema/nodes.mdx`, `docs/graph-schema/edges.mdx`,
   `schema/schema_config.yaml`.
2. **What it does operationally** — `~/Repos/OptimusKG` (`pipelines/`, `hooks/`,
   `conf/base/catalog`): the priority table, filters, crosswalks, precedence.
3. **The prior recovery** — `reference/source-build/` and the archived project
   `/home/paul/Repos/optimus-kg-model` (183,847 nodes / 25,586,837 edges, audit
   `valid`, 106/145 properties), which recovered much of (2) as policy tables.
4. **Domain judgement** — where the designs state a claim OptimusKG left implicit.

The recovery is the **claim ledger**: for each record, the domain assertion the
graph publishes, its identity, and its limitation. Provenance is evidence *for* a
claim, not the definition of it.

## The recovery is a re-reading, not a restatement

OptimusKG answers "what does this edge mean?" with "the collapse of these
sources' assertions." Its published record therefore makes no claim of its own;
its meaning is coextensive with its lineage. The recovery authors the missing
claim. The test applied to every record: **what would make it wrong?** If the only
honest answer is "the source did not say that," the record has no claim and is a
pipeline restatement.

## Five cross-cutting meaning units

### 1. Identity is a controlled accession

A CURIE or an accession is identity; a label is display. Recovered crosswalks:

- **gene**: NCBI → Ensembl via HGNC symbol (`ensembl_ncbi_mapping`); STRING
  protein → Ensembl via aliases; Open Targets targets already Ensembl.
- **disease**: UMLS, OMIM, ORPHA, DOID, EFO, MESH → MONDO through MONDO xrefs;
  otherwise the source id is kept natively.
- **drug**: ChEMBL (preferred), DrugBank and RxNorm ingredient ids; CAS/UNII used
  only as crosswalk keys in DrugCentral.
- **phenotype**: native HPO, plus MedDRA where OnSIDES states it.
- An identifier that cannot be mapped is **recorded as unresolved and not
  published** — absent, never invented.

### 2. Provenance is evidence, not a grade

`sources.direct` = datasets that asserted the fact; `sources.indirect` = datasets
reached through a primary source. It licenses tracing; it is **not** a quality
signal.

### 3. Relation assignment is a declared, deterministic collapse

One edge per ordered endpoint pair and label. When sources disagree, the
`relation` is chosen by lowest `RELATION_PRIORITY`, ties broken alphabetically;
every source assertion is retained (`relation_assertions`) and genuine opposition
is flagged (`relation_conflict`). Recovered priority (subset):

| relation | priority | | relation | priority |
| --- | ---: | --- | --- | ---: |
| INDICATION | 1 | | PARENT | 10 |
| CONTRAINDICATION | 2 | | ENZYME | 10 |
| OFF_LABEL_USE | 3 | | TRANSPORTER | 11 |
| SYNERGISTIC_INTERACTION | 1 | | CARRIER | 12 |
| drug action types (agonist, …) | 1 | | TARGET | 13 |
| IS_A / INTERACTS_WITH / ASSOCIATED_WITH / LINKED_TO | 1 | | OTHER | 100 |

`relation_conflict` is true when ≥ 2 members of a mutually-exclusive group are
present: `{INDICATION, CONTRAINDICATION, OFF_LABEL_USE}`,
`{PHENOTYPE_PRESENT, PHENOTYPE_ABSENT}`, `{EXPRESSION_PRESENT, EXPRESSION_ABSENT}`,
`{AGONIST, ANTAGONIST, INVERSE_AGONIST}`, `{ACTIVATOR, INHIBITOR}`,
`{POSITIVE_*, NEGATIVE_*}`.

**The designs do not hide this rule.** They state the collapse and the conflict as
their own premises with a limitation, because the choice is semantic, not
mechanical.

### 4. Evidence strength is heterogeneous and not comparable

Neither the graph nor the designs compare scores across sources. Carried as edge
evidence: DisGeNET DSI/DPI/EI/score/years/PMIDs/SNPs; Open Targets evidence
score/count; STRING combined score; Bgee rank/call quality; HPO frequency;
TWOSIDES PRR; GO evidence/ECO ids; CTD exposure observations.

### 5. Absence is explicit

Absent is not false. Recovered absence ledger:

| family | status | handling |
| --- | --- | --- |
| DrugBank full DB + polypeptide CSVs | HTTP 403 (licence) | declared absent |
| DrugCentral dump | present on disk (1.4 GB) but heavy | staged; not in the first slice |
| STRING, TWOSIDES | not on disk | substitutes declared (PrimeKG for PPI; see below) |
| GO GAF, HPO-A, NCBI2Reactome | not on disk | covered by Open Targets `target.go` / `pathways` / `disease_phenotype` |

`primekg/kg.csv` substitutes the private PPI file (as in `MANIFEST.md`).

## Per-node claim ledger

| type | identity | claim | limitation |
| --- | --- | --- | --- |
| gene | Ensembl ENSG | a controlled gene locus with NCBI/UniProt xrefs | NCBI-only genes stay under the NCBI id |
| disease | MONDO-preferred CURIE | a controlled disease concept | same-name diseases are distinct records |
| drug | ChEMBL/DrugBank/RxNorm | a controlled active substance | the same molecule may carry several ids |
| phenotype | HPO or MedDRA | a controlled phenotypic feature | HPO and MedDRA are not merged |
| anatomy | UBERON or CL | a controlled anatomical entity | the node carries no expression evidence |
| exposure | MeSH | a stressor category | not a measured dose |
| biological_process | GO (P) | a controlled process term | a classification, not a temporal sequence |
| cellular_component | GO (C) | a controlled component term | localization, not a resolved structure |
| molecular_function | GO (F) | a controlled function term | a capability, not measured activity |
| pathway | Reactome `R-HSA-*` | a controlled pathway | a curated grouping, not a physical complex |

## Per-edge claim ledger (27 families)

Label = endpoint pair (the edge class); `relation` is a value chosen from the
sources. `u` = OptimusKG marks the family undirected (the designs state direction
as a claim and flag the inconsistency).

| label | endpoints | relation set | u | limitation |
| --- | --- | --- | :-: | --- |
| DIS-GEN | disease → gene | ASSOCIATED_WITH | • | association ≠ mechanism |
| ANA-GEN | anatomy → gene | EXPRESSION_PRESENT / ABSENT | • | expression evidence only |
| DRG-DRG | drug → drug | SYNERGISTIC_INTERACTION / PARENT | | conflict-flagged |
| PHE-GEN | phenotype → gene | ASSOCIATED_WITH | | association ≠ mechanism |
| GEN-GEN | gene → gene | INTERACTS_WITH | • | interaction ≠ causal |
| DIS-PHE | disease → phenotype | PHENOTYPE_PRESENT / ABSENT | • | conflict-flagged |
| BPO-GEN | biological_process → gene | INTERACTS_WITH | • | |
| DRG-DIS | drug → disease | INDICATION / CONTRAINDICATION / OFF_LABEL_USE | • | conflict-flagged; not clinical |
| MFN-GEN | molecular_function → gene | INTERACTS_WITH | • | |
| DRG-PHE | drug → phenotype | ADVERSE_DRUG_REACTION / ASSOCIATED_WITH / CONTRAINDICATION / INDICATION / OFF_LABEL_USE | • | conflict-flagged |
| PWY-GEN | pathway → gene | INTERACTS_WITH | • | |
| BPO-BPO | within process | IS_A | | classification, not containment |
| DIS-DIS | within disease | PARENT | | classification |
| CCO-GEN | cellular_component → gene | INTERACTS_WITH | • | |
| DRG-GEN | drug → gene | 33 drug-action terms | | conflict-flagged |
| PHE-PHE | within phenotype | PARENT | | classification |
| MFN-MFN | within function | IS_A | | classification |
| PWY-PWY | within pathway | PARENT | | classification |
| EXP-GEN | exposure → gene | INTERACTS_WITH | | |
| EXP-DIS | exposure → disease | LINKED_TO | | linked, not causal |
| EXP-EXP | within exposure | PARENT | | classification |
| EXP-BPO | exposure → process | INTERACTS_WITH | • | |
| ANA-ANA | within anatomy | PARENT | | classification |
| CCO-CCO | within component | IS_A | | classification |
| EXP-MFN | exposure → function | INTERACTS_WITH | • | |
| EXP-CCO | exposure → component | INTERACTS_WITH | • | |
| DRG-BPO | drug → process | INDICATION | • | |

## Policy that must become declared rules

Recovered from the pipeline, where each was a filter or a coalesce:

1. relation priority + mutually-exclusive groups (above);
2. DrugBank `Species == "Humans"`; DrugCentral relationship filter + CAS/UMLS
   key requirement;
3. GO aspect partition (P/C/F); only `is_a` relations kept for GO/UBERON/HP/MONDO;
4. Reactome human-only; Bgee `UBERON`-only, drop `∩` intersections;
5. Open Targets disease-id prefix partition (`HP` → phenotype, `GO` → process);
6. HPO-over-Open-Targets precedence on `(from,to)`;
7. property `coalesce` precedence per node (name, xrefs, synonyms);
8. age parsing and boundary direction.

## Divergence ledger (where the designs differ from OptimusKG, and say so)

| OptimusKG | design | why |
| --- | --- | --- |
| collapse hidden in code | declared relation + conflict premises | a rule a reviewer must judge |
| `name` used to dedup diseases (a TODO) | identity is the CURIE, name is display | a name is not identity (rule 2) |
| inconsistent `undirected` flags | direction stated as a claim; inconsistency flagged | an undefended symmetry is a limitation |
| coarse Biolink `related to` mapping | relation value carries the domain assertion | the mapping under-specifies |
| `MFO` vs `MFN` naming | `MFN` (OptimusKG primary) | reconcile at declaration |
| validity assessed on a ~0.02% sample | no graph-wide validity claim | a sample is not the graph |

# Design B — bounded: drug-disease evidence triage

`graph-triage/` is the bounded design: one decision, one consumer. It is where
OptimusKG's most distinctive machinery — the collapse of disagreeing sources into
one flagged relation — becomes the graph's *subject* rather than a footnote.

## The argument

**Purpose.** Answer, for a drug-disease pair, which independent sources assert an
indication, a contraindication or an off-label use and with what support, so a
translational analyst can decide which associations to investigate first.

**Consumer.** A translational/pharmacology analyst building a shortlist, not a
clinician deciding what to prescribe.

**Claims.**
- A drug-disease assertion is one claim about one drug and one disease from one
  source, kept apart until compared.
- Every drug and disease is a controlled identifier.

**Limitations.** An indication is a source assertion, not clinical guidance; a
contraindication assertion is not a verdict. The graph reports agreement and
disagreement between sources; it does not adjudicate them. Scores from different
sources are not comparable and are not combined. A source absent from the graph
is absent evidence, not evidence of absence — the DrugBank and DrugCentral
families are declared absent pending licence and ingest.

## Why bounded, and why this spine

OptimusKG already flags 339 drug–disease pairs asserted as *both* an indication and
a contraindication, and tells clinical readers to read the assertion list rather
than the collapsed `relation`. That is the part of the graph where a use is
genuinely needed and where ekatlas earns its keep: the disagreement becomes a
first-class premise. A bounded graph around that decision is the sharp showcase;
the full-scope design (A) is the audit.

## Scope: content, support, out of scope

| family | role |
| --- | --- |
| **DRG-DIS** (drug-disease assertion) | **spine** — the claim being weighed |
| **DRG-GEN** (mechanism) | supporting mechanism evidence |
| **DRG-PHE** (adverse reaction) | supporting safety evidence |
| **DIS-GEN**, **PHE-GEN** | genetic / phenotype support |
| everything else (GO, anatomy, exposure, pathway, drug-drug) | out of scope, a stated limitation |

## Record inventory (as authored)

`ekatlas check` reads back: **Nodes (4)** — drug, disease, gene, phenotype —
**Edges (5)** — DRG-DIS, DRG-GEN, DRG-PHE, DIS-GEN, PHE-GEN. The `relation`,
`sources`, `relation_assertions` and `relation_conflict` properties are on the
conflict families (DRG-DIS, DRG-GEN, DRG-PHE).

## First slice

The support edge and its endpoints, from DisGeNET (a flat TSV read by the bundled
csv reader):

```
asset/disgenet.py                          Disgenet (csv, DisGeNET v7)
relation/source/associations.py            DisgenetAssociations → one row per association
binding/gene/binding.py                    gene node, keyed by NCBI id
binding/disease/binding.py                 disease node, keyed by UMLS id
binding/disease/gene_association__gene.py  DIS-GEN support edge, relation = ASSOCIATED_WITH
```

The DIS-GEN support edge is where the "one claim, one source, kept apart" property
is already visible: the edge's `relation` and `sources` values are stated, not
merged.

## Staged plan completed (except a licensed source)

1. **Drug-disease spine**: Open Targets `drug_indication` (parquet, read by the
   bundled reader) supplies the INDICATION assertion through the
   `drug_indications` derived relation. DrugCentral `omop_relationship` remains
   absent pending licence and ingest; the one-source spine is stated as a
   limitation, not as merged evidence.
2. **Drug identity**: Open Targets `drug_molecule` supplies the ChEMBL-keyed drug
   node; the OnSIDES RxNorm ingredient vocabulary supplies the ingredient-keyed
   drug node. The two identifiers are not crosswalked.
3. **Mechanism**: Open Targets `mechanism_of_action` supplies DRG-GEN through the
   `drug_mechanisms` derived relation, one representative action type per pair
   with the assertions and conflict flag recorded.
4. **Adverse**: the OnSIDES zip is decoded by a project-local adapter; the
   RxNorm ingredient and MedDRA term vocabularies name the endpoints, and the
   `adverse_effect_terms` relation keys the phenotype nodes to the terms the
   reactions name.
5. **Phenotype support**: DisGeNET rows split into a disease relation and a
   phenotype relation, so DIS-GEN and PHE-GEN carry disjoint endpoints.
6. **Targets**: the file target is the analyst's output. A database target is
   still only for a purpose that names a querying consumer.

## What this design changes from OptimusKG

The same divergences as Design A, but here they are the product: the priority
collapse and the conflict flag are declared relations whose purpose is the
comparison the analyst makes, and the merged `relation` is explicitly a single
representative rather than "the" answer.

## Evidence

```console
$ uv run pytest -q                          # 10 passed
$ uv run pyright                            # 0 errors, 0 warnings
$ uv run ekatlas check --project project    # Nodes (4), Edges (5), Source relations (8), Derived relations (7), Bindings (13)
$ uv run ekatlas run --project project      # file target graph.jsonl written

$ grep -o '"type": "[a-z_]*"' build/graph.jsonl | sort | uniq -c
  129440 "type": "disease"
   70385 "type": "disease_gene"
   20643 "type": "drug"
   59055 "type": "drug_disease"
   13896 "type": "drug_gene"
     663 "type": "drug_phenotype"
  162764 "type": "gene"
   14316 "type": "phenotype"
   13653 "type": "phenotype_gene"
```

The build smoke test executes the plan against the Open Targets parquet, the
DisGeNET TSV and the OnSIDES zip and writes the declared `graph.jsonl`. Every
edge endpoint resolves to a node of its declared kind; the drug-gene collapse
carries 30 recorded conflicts.

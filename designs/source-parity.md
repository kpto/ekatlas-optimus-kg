# Source parity — does the reproduction follow OptimusKG's pipeline?

The reproduction's purpose is to reproduce OptimusKG's canonicalization from the
**same sources**. This checks, per relation family, the source the Kedro pipeline
actually reads (from `~/Repos/OptimusKG/optimuskg/pipelines/silver/nodes/edges/*.py`)
against the source the reproduction reads.

## OptimusKG's actual per-family inputs

```
disease_gene        disgenet.diseases + opentargets.{disease,target,target_disease_associations}
anatomy_gene        bgee.gene_expressions_in_anatomy
phenotype_gene      disgenet.phenotypes + ontology.hp_xrefs + opentargets.target/associations
disease_phenotype   opentargets.disease_phenotype
disease_disease     opentargets.disease
drug_disease        drugcentral.drug_disease + opentargets.drug_indication
drug_phenotype      drugcentral.drug_phenotype + onsides.high_confidence + opentargets.drug_indication
drug_biological_process  opentargets.drug_indication
drug_gene           drugbank.drug_gene + chembl_drugbank_mapping + opentargets.drug_mechanism_of_action
drug_drug           drugbank.drug_drug + chembl_drugbank_mapping + opentargets.drug_molecule
biological/cellular/molecular *_gene   opentargets.target (go by aspect)
biological/cellular/molecular *_*      ontology.go_terms + go_relations
phenotype_phenotype ontology.hp_relations + opentargets.disease
anatomy_anatomy     ontology.uberon_terms + uberon_relations
pathway_gene        opentargets.target (pathways)
pathway_pathway     reactome.reactome_relations
gene_gene           ppi.gene_gene (private) + opentargets.ensembl_ncbi_mapping
exposure_gene       ctd.ctd_exposure_events + opentargets.target
exposure_disease    ctd.ctd_exposure_events + ontology.mondo_xrefs
exposure_exposure   ctd.ctd_exposure_events
exposure_biological_process / cellular_component / molecular_function  ctd.ctd_exposure_events + ontology.go_terms
```

## Verdict

| result | families |
| --- | --- |
| **match (24)** | the 19 below **plus the five exposure families** — `exposure_gene` (ctd + open_targets), `exposure_exposure` (ctd), `exposure_biological_process` / `exposure_cellular_component` / `exposure_molecular_function` (ctd + go) — now sourced from CTD exactly as OptimusKG wires them |
| **declared substitution / gap (3)** | `gene_gene` (OptimusKG's PPI file is private → PrimeKG, per `MANIFEST.md`); `drug_gene`, `drug_drug` (their DrugBank legs are HTTP-403 blocked) |

The 19 matched families: disease_gene, anatomy_gene, phenotype_gene, disease_phenotype, GO-gene ×3, GO-GO ×3, disease_disease, anatomy_anatomy, drug_disease, drug_phenotype, drug_biological_process, phenotype_phenotype, pathway_gene, pathway_pathway, exposure_disease.

**Status: the exposure divergence was a defect and is corrected** — the five families moved 3/33 → 33/33 and overall range 63% → 96%. One sub-part is deferred and stated inline: `exposure_exposure` follows the marker∈stressor + `PARENT` rule but does not canonicalise direction (≈83 pairs could appear in both orders), which needs a project-local relation op.

## Node-property legs

The same check applies to the node payloads. The disease and phenotype records
carry six keys (`concept_ids`, `concept_names`, `umls_cui`, `snomed_full_names`,
`cui_semantic_type`, `snomed_concept_ids`) that the reproduction had recorded as
licence-absent. OptimusKG reads them from its **DrugCentral leg**, not from a UMLS
or SNOMED download: `bronze/nodes/drugcentral.py` groups `omop_relationship` by
the resolved disease or phenotype id and aggregates the concept columns, and
`silver/nodes/nodes/disease.py` / `phenotype.py` select them onto the node. The
reproduction now follows that leg: `drugcentral_disease_attributes` and
`drugcentral_phenotype_attributes` aggregate the archive's
`drugcentral_omop_relationships` relation through the declared `disease_identity`
and `phenotype_identity` crosswalks, and the disease and phenotype node bindings
carry the six keys. Disease moves 12/18 → 18/18 and phenotype 12/19 → 18/19.

## The divergence, as found (history)

The five exposure families were built from PrimeKG interaction rows, which carry
none of the exposure-event fields, on the (false) assumption that CTD had no
exposure→gene or exposure→GO links. Verified against the file, CTD **does** carry
them:

| CTD carries | evidence |
| --- | --- |
| exposure → gene | 125,625 rows where `exposuremarkerid ≠ exposurestressorid`, markers like `BDNF`, `AHRR`, `ALCAM`, `SAA1`, `CRP` |
| exposure → GO | 4,766 rows where `phenotypeid` is `GO:…` (572 distinct), e.g. `menopause → GO:0042697` |
| exposure → disease | 8,141 rows with a disease id |
| the exposure profile | the 31 `Evidence*`/`age*`/`races`/`methods`/… fields |

So the divergence is not a data-availability problem, and it is the cause of the
150-key coverage loss (30 keys on each of the five families). It is being corrected
by routing those families through `ctd_exposure_events`, matching OptimusKG.

## Why it matters

The two *legitimate* divergences are forced by access (a private file; a 403). The
five exposure ones were **not** — they were an under-verified source substitution
buried in the build, which the schema's own declared properties then exposed as a
coverage gap. That is the class of hidden assumption the reproduction is meant to
surface, and the reason the coverage metric is worth watching.

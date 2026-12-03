# Source parity — does the reproduction follow OptimusKG's pipeline?

The reproduction's purpose is to reproduce OptimusKG's canonicalization from the
**same sources**. This checks, per relation family, the source the Kedro pipeline
actually reads (from `~/Repos/OptimusKG/optimuskg/pipelines/silver/nodes/edges/*.py`)
against the source the reproduction reads.

## OptimusKG's actual per-family inputs

```
disease_gene        disgenet.diseases + opentargets.{disease,target,target_disease_associations}
                    (associations filtered to drop HP/GO/UBERON)
anatomy_gene        bgee.gene_expressions_in_anatomy
phenotype_gene      disgenet.phenotypes + ontology.hp_xrefs + opentargets.target/associations
                    (associations filtered to the HP ids)
disease_phenotype   opentargets.disease_phenotype (disease filtered to drop HP)
disease_disease     opentargets.disease (parents; child filtered to drop HP/GO, parent drop GO)
drug_disease        drugcentral.drug_disease + opentargets.drug_indication
                    (indications filtered to drop HP/GO)
drug_phenotype      drugcentral.drug_phenotype + onsides.high_confidence + opentargets.drug_indication
drug_biological_process  opentargets.drug_indication (filtered to GO)
drug_gene           drugbank.drug_gene + chembl_drugbank_mapping + opentargets.drug_mechanism_of_action
drug_drug           drugbank.drug_drug + chembl_drugbank_mapping + opentargets.drug_molecule
biological/cellular/molecular *_gene   opentargets.target (go by aspect)
biological/cellular/molecular *_*      ontology.go_terms + go_relations
phenotype_phenotype ontology.hp_relations + opentargets.disease (HP->HP parents)
anatomy_anatomy     ontology.uberon_terms + uberon_relations
pathway_gene        opentargets.target (pathways)
pathway_pathway     reactome.reactome_relations
gene_gene           ppi.gene_gene (private) + opentargets.ensembl_ncbi_mapping
exposure_gene       ctd.ctd_exposure_events + opentargets.target
exposure_disease    ctd.ctd_exposure_events + ontology.mondo_xrefs
exposure_exposure   ctd.ctd_exposure_events
exposure_biological_process / cellular_component / molecular_function  ctd.ctd_exposure_events + ontology.go_terms
```

Source citations for the legs this revision changed:

| leg | OptimusKG file:line |
| --- | --- |
| `exposure_disease` joins CTD to MONDO xrefs | `optimuskg/pipelines/silver/nodes/edges/exposure_disease.py:15` (`.join(mondo_xrefs, left_on="disease_id", right_on="xref_id", how="inner")`), `:267` (`"mondo_xrefs": "bronze.ontology.mondo_xrefs"`) |
| the MeSH→MONDO mapping is the ontology's stated xrefs | `optimuskg/pipelines/bronze/nodes/ontology/mondo.py:129-147` (`mondo_xrefs` = non-deprecated terms' `meta.xrefs.val`) |
| the disease node joins the disease ontology for name/description/xrefs | `optimuskg/pipelines/silver/nodes/nodes/disease.py:39-51` (join `mondo_terms`), `:96-100` (`Source.MONDO`) |
| `phenotype_gene` merges the Open Targets HP associations with DisGeNET+HPO | `optimuskg/pipelines/silver/nodes/edges/phenotype_gene.py:17-39` (OT leg filtered `disease_id.str.contains("HP")`), `:118-122` (inputs include `target_disease_associations`) |
| `disease_gene` drops the HP/GO/UBERON associations | `optimuskg/pipelines/silver/nodes/edges/disease_gene.py:40-45` (`~contains("HP")`, `~starts_with("GO_")`, `~starts_with("UBERON_")`) |
| `phenotype_phenotype` concatenates HPO with the Open Targets HP→HP parents | `optimuskg/pipelines/silver/nodes/edges/phenotype_phenotype.py:34-52` (OT leg: `parents` from, `id` to, both `starts_with("HP_")`) |
| `disease_disease` drops the HP/GO parent rows | `optimuskg/pipelines/silver/nodes/edges/disease_disease.py:11-21` |
| the DrugCentral clinical scope | `conf/base/catalog/landing/drugcentral/psql_dump.yaml` (`WHERE relationship_name IN ('indication', 'contraindication', 'off-label use')`) |
| `disease_phenotype` drops the `HP`-keyed disease rows | `optimuskg/pipelines/silver/nodes/edges/disease_phenotype.py:25` (`filter(~pl.col("disease").str.contains("HP"))`) |
| `drug_disease` drops the `HP`/`GO` Open Targets indications | `optimuskg/pipelines/silver/nodes/edges/drug_disease.py:42-43` (`filter(~contains("HP") & ~starts_with("GO"))`), `:199` (input `bronze.opentargets.drug_indication`) |
| the DrugCentral drug-disease leg routes `HP_` targets to drug-phenotype | `optimuskg/pipelines/bronze/nodes/drugcentral.py:80-83` (`drug_disease = drugcentral_edges.filter(~starts_with("HP_"))`, `drug_phenotype = …filter(starts_with("HP_"))`) |
| `drug_phenotype` reads the Open Targets `HP` indications | `optimuskg/pipelines/silver/nodes/edges/drug_phenotype.py:62` (`filter(pl.col("disease").str.contains("HP"))`) |
| `drug_biological_process` reads the Open Targets `GO` indications | `optimuskg/pipelines/silver/nodes/edges/drug_biological_process.py:25` (`filter(starts_with("GO"))`) |
| the disease node drops the `GO_`/`HP_`/`UBERON_` ids | `optimuskg/pipelines/silver/nodes/nodes/disease.py:31-33` |

## Verdict

| result | families |
| --- | --- |
| **same source (24)** | `disease_gene`, `anatomy_gene`, `phenotype_gene`, `disease_disease`, `disease_phenotype`, `drug_disease`, `drug_phenotype`, `drug_biological_process`, GO-gene ×3, GO-GO ×3, `phenotype_phenotype`, `anatomy_anatomy`, `pathway_gene`, `pathway_pathway`, `exposure_gene`, `exposure_disease`, `exposure_exposure`, exposure-GO ×3 |
| **declared substitution / gap (3)** | `gene_gene` (the private PPI file → PrimeKG, per `MANIFEST.md`; see `primekg-unfolding.md` for whether the primaries could replace it); `drug_gene`, `drug_drug` (their DrugBank legs are HTTP-403 blocked, so only the Open Targets leg is read) |

The three families that differed only in the `WHERE` the pipeline applies to the
same table are now partitioned the same way. The platform's disease,
disease-phenotype and drug-indication tables state phenotype, process and anatomy
concepts under their own namespaces; the reproduction now excludes those
namespaces from the disease families at the same points the pipeline does:

- `disease_phenotype` reads `ot_disease_phenotype_pairs`, which drops the 467
  `HP`-keyed disease rows.
- `drug_disease` reads `ot_drug_disease_indications` (the Open Targets
  indications whose target is a disease concept) and `drugcentral_drug_diseases`
  through the namespace-filtered `disease_identity` crosswalk, so the 25,888
  `HP`/`GO` targets the pipeline drops are not drug-disease edges; the Open
  Targets rows are read instead by `drug_phenotype` and `drug_biological_process`
  and the DrugCentral `HP` rows by `drug_phenotype`.
- the disease record reads `ot_disease_disease_branch`, which drops the 2,342
  `HP_`/`GO_`/`UBERON_` register ids, and `drugcentral_disease_attributes` reads
  the same namespace-filtered crosswalk, so no disease node carries one of those
  prefixes.

One endpoint-resolution caveat is declared, not hidden. The platform states 143
`disease_disease` parent rows whose parent is an `HP_` concept. The pipeline
keeps those rows but its disease node set drops their parent, leaving the
endpoint unresolved; the reproduction drops those rows (their parent belongs to
the phenotype namespace) so every edge endpoint resolves.
`ot_disease_disease_parent_edges` is the declared relation at which that is
stated. The phenotype and process legs cover the dropped drug rows: all 3,677
Open Targets `HP` and 62 `GO` pairs appear in
`drug_phenotype`/`drug_biological_process`, and 22,456 of the 22,514 DrugCentral
`HP` pairs do too — the remaining 58 name a UMLS concept an `HP` register id
denotes but the HPO release does not cross-reference, the stated limit of the
`phenotype_identity` crosswalk.

### The legs this revision aligned

- **`exposure_disease` now reads the disease ontology, not the platform's
  cross-references.** The reproduction previously mapped CTD's MeSH outcome
  through Open Targets disease `dbXRefs`; it now maps it through the disease
  ontology's stated MeSH cross-references, as the pipeline does
  (`exposure_disease.py` → `bronze.ontology.mondo_xrefs`). The two mappings are
  not the same: measured on the pinned releases, the Open Targets register
  reaches 6,132 MeSH ids the ontology does not, and the ontology reaches 2,449
  the register does not.
- **The disease record has the ontology leg.** `disease_mondo_terms` publishes
  the ontology's own label, definition and cross-references for each class the
  exposure resolution places in the graph, bound with the `mondo` source tag, so
  the record carries the ontology's vocabulary where the platform does not list
  the class.
- **`phenotype_gene` reads the platform's HP associations.** The platform's
  aggregate associations whose disease is an `HP_` identifier (793,279 rows) are
  now a declared relation (`ot_phenotype_gene_associations`) bound to
  `phenotype_gene`, and the `disease_gene` leg drops them
  (`ot_disease_gene_associations`), exactly as `phenotype_gene.py` / `disease_gene.py`
  partition them.
- **`phenotype_phenotype` reads the platform's HP→HP parents.** `ot_phenotype_parent_edges`
  (the platform's `HP_` child with `HP_` parent) is bound to `phenotype_phenotype`,
  and `disease_disease` reads `ot_disease_disease_parent_edges`, which drops the
  `HP`/`GO` child rows, as `phenotype_phenotype.py` / `disease_disease.py` do.
- **The DisGeNET disease crosswalk drops the same namespaces.** `disgenet_canonical`
  now reads `disease_identity` through a namespace filter that excludes `HP`, `GO`
  and `UBERON`, matching the pipeline's `diesase_id_umls_map`
  (`disease_gene.py:19-35`), so a curated disease whose UMLS reference meets a
  phenotype, process or anatomy concept keeps its native identifier rather than
  becoming a `disease_gene` edge under an `HP_` key.
- **The disease families exclude the phenotype/process/anatomy namespaces.**
  `ot_disease_phenotype_pairs` drops a pair whose disease is an `HP`/`GO` key;
  `ot_drug_disease_indications` drops an Open Targets indication whose target is
  an `HP`/`GO` key, and `drugcentral_drug_diseases` reads `disease_identity`
  through the same namespace filter; `ot_disease_disease_branch` drops the
  `HP_`/`GO_`/`UBERON_` register ids, and `drugcentral_disease_attributes` reads
  the filtered crosswalk; and `ot_disease_disease_parent_edges` drops a parent
  outside the disease namespace so `disease_disease` stays within it. Measured on
  the rebuilt graph: the disease record fell to 42,411 (from 44,753), and
  `disease_phenotype` to 157,144, `drug_disease` to 85,168 and `disease_disease`
  to 47,753, with zero `HP_`/`GO_`/`UBERON_` endpoints left in any disease
  family.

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
`drugcentral_omop_relationships` relation, scoped to the archive's
`indication`, `contraindication` and `off-label use` relationships (the landing
query's filter; the pinned archive spells the third value `off-label` and states
1,143 such rows, so the scoped set is the indication and contraindication rows),
through the declared `disease_identity` and `phenotype_identity` crosswalks, and
the disease and phenotype node bindings carry the six keys.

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

So the divergence is not a data-availability problem. The first correction routed
those families through `ctd_exposure_events`, matching OptimusKG; this revision
corrects the remaining three legs the same source check found.

## Why it matters

The two *legitimate* divergences are forced by access (a private file; a 403). The
exposure-disease, phenotype-gene and phenotype-parent divergences were **not** —
they were under-verified source substitutions buried in the build, which the
schema's own declared properties then exposed. That is the class of hidden
assumption the reproduction is meant to surface, and the reason the source check
is worth keeping.

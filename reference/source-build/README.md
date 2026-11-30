# Source-data build

This is a graph built from real public releases through the project's declared
public-database chain. There is no ad hoc data-generation script in the build
path.

## Sources used

| Source | Release | What it contributes |
| --- | --- | --- |
| Open Targets | Platform 24.09 (including `targets`, `diseases`, `molecule`, association, indication and mechanism files) | disease-gene, disease-phenotype, phenotype-gene, GO-gene, drug-disease, drug-gene and drug-BP claims; gene, disease and drug node attributes |
| DisGeNET | v7 curated gene-disease associations | disease-gene claims |
| Reactome | current pathway, relation and NCBI2Reactome files | pathway-gene claims and pathway hierarchy |
| Human Phenotype Ontology | `hp-full.json`, `phenotype.hpoa`, `genes_to_phenotype.txt` | phenotype hierarchy, disease-phenotype and phenotype-gene claims |
| MONDO | `mondo.json` (2025-08-05) | disease labels, hierarchy and disease crosswalks |
| UBERON | `human-view.json` (2026-04-01) | anatomy terms and hierarchy |
| Gene Ontology | `go-plus.json`, `goa_human.gaf.gz` | GO term hierarchy and GO-gene annotations |
| HGNC | approved-gene download with Ensembl and NCBI IDs | gene labels and the NCBI-to-Ensembl crosswalk |
| Bgee | v15.2 expression calls | anatomy-gene expression claims |
| CTD | exposure events | exposure-disease, exposure-gene, exposure-exposure and exposure-GO claims |
| OnSides | v3.1.0 | drug-phenotype adverse-reaction claims |
| STRING | v12.0 human links and aliases | gene-gene interaction claims |
| TWOSIDES | current | drug-drug co-report claims |

DrugBank and DrugCentral remain declared in the model. DrugBank is licensed and
DrugCentral's dump was unavailable for this run; their source slices are emptied,
not inherited from the fixture. Their families remain declared and bound.

## The level chain

`biomedical_kg/levels/` declares the chain. The framework compiles artifact
producers and consumers; it does not order steps by name.

```text
L1  observe.<source>      biomedical.observation.<source>
L2  evidence.<source>     biomedical.evidence.<source>
L3  assemble              core.data.table.<relation>
L4  source/projection/binding steps
L5  file, meta_graph, semantic_audit
```

- L1 readers keep every provider column in a source-native JSON payload.
- L2 contracts declare projection, filters, grouping, property maps and loss.
- L3 applies `roles.csv`, `source_relations.csv`, identity policy and crosswalk
  evidence, then writes the model files L4 reads.
- The `ModelPlanner` consumes the open `biomedical.evidence.**` pattern. Adding
  a source adds an L1 reader and its contracts; no consumer changes.
- There is no `IngestSpec`, no `depends_on`, no named barrier and no global
  ingest gate.

Run it with:

```console
BIOMEDICAL_KG_MODE=source \
BIOMEDICAL_KG_SOURCE_CACHE="$PWD/source_cache" \
BIOMEDICAL_KG_DATA="$PWD/data/source-build" \
BIOMEDICAL_KG_OUTPUT="$PWD/data/build" \
uv run python -m biomedical_kg.build
```

The build writes `l1_observations/`, `l2_evidence/` and `l3_model/` beside the
published graph, so every level can be inspected or reused.

## Result

```text
nodes: 183,847
edges: 25,586,837
audit: valid
```

All ten node types and all twenty-seven relation families have rows. Property
coverage is 106 of the 145 OptimusKG names present; the other 39 are absent with
a declared reason (28 DrugCentral unavailable, 10 licensed, 1 not released), and
22 source-specific extra keys are also present.

These are results of the pinned release snapshot, not targets. The full graph is
published as one compressed `data/build/graph.parquet` file, not as
line-oriented JSONL. It is large and is not committed; only the audit report and
meta-graph are committed.

## Limits

This build is **scale-equivalent, topology-complete and property-mapped** to the
OptimusKG contract.

- Every node publishes one `properties` JSON object and every edge one
  `properties` JSON array of per-assertion objects. All 145 OptimusKG property
  names outside the four first-class edge slots are mapped in
  `biomedical_kg/data/policy/property_schema.csv`.
- Open Targets `targets`, `diseases` and `molecule` are ingested. Gene, disease
  and drug attributes, including drug names, SMILES, approval status and
  clinical phase, are carried in node properties.
- Source scores and statistics are carried in edge properties: DisGeNET
  DSI/DPI/EI/score/years/PMID/SNP counts, Open Targets evidence score and count,
  STRING combined score, Bgee rank and call quality, HPO frequency and evidence,
  GO evidence and ECO ids, CTD exposure observations, and TWOSIDES PRR.
- Open Targets overall associations are ingested, not the raw `evidence/`
  datasource table. The aggregate evidence score and count, GO annotations and
  disease-phenotype evidence struct are carried.
- Licensed or unavailable values remain explicitly absent rather than guessed:
  DrugBank (licence), DrugCentral (dump unavailable), and UMLS/SNOMED (licence).
  CTD age values are split into mean, median, range, open-range and point views;
  the raw value is retained in `age_raw`.
- Thirteen declared releases cover the retained landing inputs. DrugBank is
  licensed and DrugCentral's dump was unavailable; their families stay declared
  and bound.

These are source-availability gaps, not missing node types, relation families or
silently flattened properties.

## Identity mapping

- gene: NCBI -> Ensembl through HGNC; STRING protein -> Ensembl through its
  aliases; Open Targets targets are already Ensembl;
- disease: UMLS, OMIM, ORPHA, DOID, EFO, MESH and Open Targets disease IDs map to
  MONDO where the release provides an xref, otherwise the source ID is accepted
  natively by the identity policy;
- phenotype: native HPO, plus MedDRA where OnSides states it;
- anatomy: native UBERON and CL;
- GO: native GO;
- pathway: native Reactome `R-HSA-*`;
- drug: native ChEMBL, DrugBank, RxNorm and MedDRA where the source states it.

Unresolved source identifiers remain in `unresolved_identifier_claim`; they are
not published as graph nodes or edges.

## Reproduce

```console
# 1. Populate source_cache with the files pinned in sources.csv.
# 2. Build and audit in one command.
BIOMEDICAL_KG_INGEST=1 \
BIOMEDICAL_KG_SOURCE_CACHE="$PWD/source_cache" \
BIOMEDICAL_KG_DATA="$PWD/data/source-build" \
BIOMEDICAL_KG_OUTPUT="$PWD/data/build" \
uv run python -m biomedical_kg.build
```

`sources.csv` pins every release file by size and SHA-256. `build_report.json`
and `meta_graph.json` are the audit and catalogue artifacts from the run.
`property_coverage.json` records every property key present in the published
graph and gives the declared reason for each absent key. `workflow_plan.json` is
the compiled framework plan for the full level-chain build: every
`observe.*`, `evidence.*`, model-table, projection, binding and product step,
with the blueprint provenance the framework records.

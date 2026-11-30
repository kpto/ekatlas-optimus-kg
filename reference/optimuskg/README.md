# OptimusKG reference material

This directory is the evidence base for recovering OptimusKG's **semantics**:
what the graph claims, what its node and edge types mean, which properties they
carry, where provenance comes from and which limits the authors state.

It is **not** a construction input. Nothing here is an asset, a binding or a
source table. The project still builds from the underlying releases.

## What is here

| Path | Contents | Provenance |
| --- | --- | --- |
| `docs/` | OptimusKG documentation source: introduction, graph schema, client, showcase, citation, licence | `mims-harvard/OptimusKG` at `4fb3529`, `docs/content` |
| `paper/optimuskg.pdf` | Manuscript PDF | arXiv `2604.27269v3`, 2026-09-01 |
| `paper/optimuskg.html` | Manuscript HTML | arXiv `2604.27269v3` |
| `paper/optimuskg.md` | Text/Markdown extraction of the manuscript | generated from the HTML |
| `paper/arxiv-metadata.xml` | arXiv metadata record | `export.arxiv.org` |
| `paper/citation.bib` | Citation record | manuscript metadata |
| `schema/schema_config.yaml` | BioCypher node/edge label and property schema | `conf/base/biocypher` |
| `schema/biocypher_config.yaml` | BioCypher configuration | `conf/base/biocypher` |
| `catalog/` | 104 landing/bronze/silver/gold catalog entries with origin, version and checksum | `conf/base/catalog` |
| `repo-README.md` | Repository README and citation | `mims-harvard/OptimusKG` at `4fb3529` |

## First pass

`SEMANTICS-FIRST-PASS.md` records what the docs and manuscript state directly:
the base node/edge contract, the 10/27 labels, provenance, relation collapse
and the count discrepancies.

## Primary reading order

1. `docs/graph-schema/nodes.mdx` — the 10 entity types and their properties.
2. `docs/graph-schema/edges.mdx` — the 27 relation types and their properties.
3. `schema/schema_config.yaml` — the machine-readable label/property schema.
4. `paper/optimuskg.md` — Methods, Data Record, Technical Validation.
5. `catalog/landing/` — the source releases behind the graph.
6. `paper/optimuskg.md` — Data availability and licence section.

## Counts are not one truth

The repository, website and manuscript describe different releases. Record the
source with every count:

| Source | Nodes | Edges | Property values | Property keys | Sources / ontologies |
| --- | ---: | ---: | ---: | ---: | --- |
| arXiv abstract v3 | 190,939 | 21,818,752 | 109,665,797 | 145 | 18 ontologies |
| Repository README | 192,813 | 21,834,669 | 109,754,062 | 145 | 65 sources, 18 ontologies |
| Website | 192,813 | 21,834,669 | 109,754,062 | — | 65 sources, 18 ontologies |
| Earlier HTML/abstract variant | 190,531 | 21,813,816 | 110,276,843 | 150 | 18 ontologies |

Do not use a count as a target until the release version is fixed. The paper's
Data Record section is the semantic description; the Dataverse release is the
artifact.

## Caution

- The paper and docs describe the authors' model, not our model. They are
  evidence for semantics, not a specification to copy.
- The catalog and schema are from commit `4fb3529`; check the release version
  when comparing counts or properties.
- Nested properties in the published Parquet are not the same as the BioCypher
  schema. The paper describes both the flat JSON-property files and the
  stratified typed files.

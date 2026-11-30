# Semantic recovery index

Use this as the reading map for the first semantic pass.

| Question | Primary evidence | Secondary evidence |
| --- | --- | --- |
| What are the 10 entity types? | `docs/graph-schema/nodes.mdx`; `paper/optimuskg.md` §Data Record / Node records | `schema/schema_config.yaml` |
| What are the 27 relation types? | `docs/graph-schema/edges.mdx`; `paper/optimuskg.md` §Data Record / Edge records | `schema/schema_config.yaml` |
| What does each edge assert, and in which direction? | `docs/graph-schema/edges.mdx`; paper edge records | edge code in the source repo |
| Which properties belong to each type? | `schema/schema_config.yaml`; docs schema pages | paper node/edge records |
| What does provenance mean? | paper §Graph construction; `docs/graph-schema` | silver `sources` / `relation_assertions` code |
| Which sources feed the graph? | `catalog/landing/`; paper §Primary data resources | `repo-README.md` |
| Which ontologies are used? | paper §Primary ontologies; `catalog/landing/ontology/` | BioPortal/origin metadata |
| How is Biolink used? | paper §Ontology harmonization | `schema/biocypher_config.yaml` |
| How are relations collapsed? | paper §Graph construction; edge records | silver edge code and relation-priority constants |
| What quality checks exist? | paper §Technical Validation | `hooks/quality_checks_hooks.py` |
| What are the stated limits? | paper §Usage Notes; docs licence | `README` and catalogue |
| What is the release format? | paper §Release documents | Dataverse/Parquet description |
| What are the exact counts? | paper abstract/Data Record | website, README, Dataverse; record the version |
| What licence applies? | `docs/license.mdx`; paper §Data availability | per-source licences in catalog metadata |
| How do consumers use it? | `docs/optimuskg-client`; `docs/showcase.mdx` | paper §Usage Notes |

## First extraction targets

1. Node semantics: label, meaning, identity, properties, absence.
2. Edge semantics: label, source/target types, direction, relation property, properties, provenance.
3. Ontology alignment: Biolink class/predicate, tail ontologies, identifier policy.
4. Provenance: direct/indirect sources, assertions, conflict, evidence.
5. Limits: what the graph does not claim, coverage gaps and quality boundaries.

Do not extract counts first. Extract the contract first; counts follow the
release.

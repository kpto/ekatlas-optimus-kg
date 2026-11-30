# First semantic pass

This is what the documentation and manuscript state directly. It is evidence,
not yet a model.

## Base node contract

From `docs/graph-schema/nodes.mdx`:

```text
id          String   globally unique CURIE, e.g. ENSG00000141510
label       String   three-letter node type, e.g. GEN
properties  Struct   type-specific properties; JSON in the flat file
sources     Struct   provenance
  direct    List[String]  datasets that directly contributed the entity
  indirect  List[String]  datasets that referenced the entity
```

The flat `nodes.parquet` serialises `properties` as JSON. The stratified
`nodes/<label>.parquet` files materialise it as a native struct.

## Ten node types

| Type | Label | Properties in `schema_config.yaml` |
| --- | --- | ---: |
| gene | `GEN` | 28 |
| anatomy | `ANA` | 6 |
| exposure | `EXP` | 4 |
| drug | `DRG` | 43 |
| disease | `DIS` | 18 |
| phenotype | `PHE` | 19 |
| biological process | `BPO` | 6 |
| cellular component | `CCO` | 6 |
| molecular function | `MFN` | 6 |
| pathway | `PWY` | 3 |

**Discrepancy:** our model currently uses `MFO`; OptimusKG uses **`MFN`**.
That must be reconciled before any conformance work.

## Base edge contract

From `docs/graph-schema/edges.mdx`:

```text
from        String   source node CURIE
to          String   target node CURIE
label       String   edge type, e.g. DIS-GEN
relation    String   relation type, e.g. ASSOCIATED_WITH
undirected  Boolean  true when the edge has no intrinsic direction
properties  Struct   edge-specific properties; JSON in the flat file
sources     Struct   direct and indirect source datasets
```

Edge-specific properties can also include:

```text
relation_assertions  List[Struct]  every {source, relation} assertion
relation_conflict    Boolean       mutually exclusive relations are present
```

## One edge per pair

OptimusKG guarantees **at most one edge per (`from`, `to`, `label`)**.

When sources disagree, the relation with the **lowest `RELATION_PRIORITY` wins**;
ties break alphabetically. The collapse is not lossy:

- `relation_assertions` keeps every source assertion;
- `relation_conflict` records genuine disagreement, such as `INDICATION` vs
  `CONTRAINDICATION`.

This is a semantic contract, not just a deduplication rule.

## Relation labels are endpoint pairs; relations are properties

Examples:

| Label | Direction | Relations |
| --- | --- | --- |
| `DIS-GEN` | undirected | `ASSOCIATED_WITH` |
| `ANA-GEN` | undirected | `EXPRESSION_PRESENT`, `EXPRESSION_ABSENT` |
| `DRG-DIS` | undirected | `INDICATION`, `CONTRAINDICATION`, `OFF_LABEL_USE` |
| `DRG-GEN` | directed | activator/agonist/antagonist/inhibitor/... |
| `GEN-GEN` | undirected | `INTERACTS_WITH` |
| `BPO-GEN` | undirected | `INTERACTS_WITH` |
| `DIS-PHE` | undirected | `PHENOTYPE_PRESENT` |
| `PWY-GEN` | undirected | `INTERACTS_WITH` |
| hierarchy labels | directed | `PARENT` or `IS_A` |

The edge class is the label; the relation is chosen from source assertions. This
matches our current topology model, except that we do not yet carry an
`undirected` property or the full relation sets.

## Provenance

Nodes carry `sources.direct` / `sources.indirect`.

Edges carry the same, plus `relation_assertions` and `relation_conflict` where
sources disagree. The manuscript says provenance enables evidence tracing and
updates; the graph is designed for FAIR use.

## Ontology alignment

The manuscript says:

- the upper ontology is the **Biolink Model**;
- construction harmonises ontologies with **BioCypher**;
- 18 ontologies and controlled vocabularies are used;
- node/edge types retain type-specific properties and cross-references.

The docs and BioCypher schema define labels and properties. They do not define a
separate semantic layer beyond those declarations.

## Counts are release-dependent

| Source | Nodes | Edges | Values | Keys |
| --- | ---: | ---: | ---: | ---: |
| arXiv v3 | 190,939 | 21,818,752 | 109,665,797 | 145 |
| Repository README | 192,813 | 21,834,669 | 109,754,062 | 145 |
| Website | 192,813 | 21,834,669 | 109,754,062 | — |
| Earlier abstract variant | 190,531 | 21,813,816 | 110,276,843 | 150 |

The release must be pinned before using a count as a target.

## What these sources do not state

- the full `RELATION_PRIORITY` table;
- the exact source-to-property precedence;
- the exact null/default/filter policy per edge;
- the nested-property storage policy beyond flat JSON vs stratified struct;
- the full identifier crosswalk precedence;
- the exact LCC and quality-check policy.

Those live in the pipeline code, not in the documentation or manuscript. They
are the next recovery target.

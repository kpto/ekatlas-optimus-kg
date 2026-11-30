# Design A — full scope: cross-domain connection

`graph/` is the faithful re-expression of OptimusKG: one graph, all ten node
types and all twenty-seven edge families, rooted on OptimusKG's own implicit
purpose. It is a real, gated ekatlas project; this file is its argument and its
staged plan.

## The argument

**Purpose.** Answer, for any entity in this graph, which entities in other
biomedical domains it is connected to and through what evidence, so a researcher
or an agent can assemble cross-domain hypotheses that no single source supports
alone.

**Why this purpose and not "unification".** The manuscript names the purpose
itself, about the feature that makes OptimusKG distinct from every single-domain
source: exposures are included *because they connect non-genetic factors to
molecular mechanisms and clinical outcomes* (`paper/optimuskg.md:29`), and the
product is measured by metapath counts over path lengths 1–4 (Figure 1d). The one
first-order thing OptimusKG does is **connect domains under one identity**. That
is a use about the world (a connection can be false), unlike "unification", which
is a property of the artifact. The breadth of 27 families is content for this one
use, not twenty-seven uses.

**Claims.**
- Every node is a controlled identifier from a Biolink-namespaced vocabulary, or
  it is absent from the graph.
- Every edge is at most one per ordered endpoint pair and label, and carries the
  source assertions it was collapsed from.

**Limitations.** A connection is not a mechanism and not a cause; agreement
between sources is not confirmation. Evidence strength is heterogeneous across
sources and domains and is not comparable. Where sources disagree the edge keeps
one deterministic representative and flags the disagreement; it is not
adjudicated. A missing path means no source asserted a connection. The graph is
human-context and covers the pinned releases only.

## Scope: content vs. limitation

All ten node types and all twenty-seven edge families are **content**. The
bounding is provided by the limitations above, not by excluding families: the
breadth serves the one use of connection. The edge class is the endpoint pair
(e.g. `DIS-GEN`); the `relation` is a value on the edge, and the collision and
disagreement semantics of OptimusKG are declared as edge properties:

```text
DiseaseGeneEdge(Edge[DiseaseNode, GeneNode])   # label DIS-GEN
  relation          : PropertySlot[str]        # one deterministic representative
  sources           : PropertySlot[Array[str]] # direct + indirect datasets
  relation_assertions, relation_conflict       # on the five conflict families only
```

## Record inventory (as authored)

`ekatlas check` reads back: **Nodes (10)**, **Edges (27)**, twenty-two source
relations, twelve derived relations and sixty bindings. The 10 nodes and 27
families are the ten/27 of OptimusKG, including `molecular_function` for `MFN`
(the OptimusKG-primary spelling).

## Evidence produced

Every declared node type produces one record per build key and every edge
endpoint resolves to a node of its declared type. The build writes **323,787
nodes** and **21,408,242 edges** to `graph.jsonl`:

```text
10 node types (records == distinct build_key):
  gene 122,695; disease 50,636; phenotype 40,667; biological_process 30,806;
  pathway 23,664; drug 20,851; anatomy 15,907; molecular_function 12,794;
  cellular_component 4,571; exposure 1,196
27 edge families (all endpoints resolved):
  disease_gene 10,647,943; anatomy_gene 9,261,153; gene_gene 642,150;
  biological_process_gene 158,410; disease_phenotype 157,611;
  cellular_component_gene 105,309; molecular_function_gene 90,933;
  drug_disease 59,055; disease_disease 51,062; pathway_gene 46,977;
  biological_process_biological_process 44,495; phenotype_phenotype 42,629;
  pathway_pathway 23,762; anatomy_anatomy 20,030; phenotype_gene 13,653;
  molecular_function_molecular_function 12,588; drug_gene 10,070;
  cellular_component_cellular_component 4,642; drug_drug 4,296;
  exposure_exposure 4,140; exposure_disease 3,717; exposure_biological_process 1,625;
  exposure_gene 1,212; drug_phenotype 663; exposure_molecular_function 45;
  drug_biological_process 62; exposure_cellular_component 10
```

Human records are not crosswalked between sources, so a ChEMBL drug and an
RxNorm ingredient, an Ensembl gene and an Entrez gene, and an HPO phenotype and a
MedDRA or UMLS phenotype remain separate records; the limitations above state each
case. Each edge endpoint is published in the key space its edge reads, and a
node's same-key rows are folded to one deterministic representative.

## First slice

The first slice is a real cross-domain edge family, built end to end:

```
asset/hgnc.py + asset/disgenet.py          the HGNC register and DisGeNET v7
relation/source/genes.py, associations.py  gene_names; disgenet_associations
binding/gene/binding.py, disgenet_binding  gene nodes (HGNC ∪ DisGeNET, keyed by NCBI id)
binding/disease/binding.py                 disease nodes (keyed by UMLS id)
binding/disease/gene_association__gene.py  DIS-GEN edges, relation ASSOCIATED_WITH
```

It builds **63,425 nodes** (52,244 genes, 11,181 diseases) and **84,038 DIS-GEN
edges** — a traversable disease→gene connection, not isolated records. Two gene
sources meet in the same NCBI key space, so the workflow carries the
de-duplication guard.

## Staged plan

1. **Identity backbone** (next): MONDO/DOID/Orphanet/HPO/UBERON/GO term adapters
   (OBO-graph JSON and RDF/XML OWL are not bundled readers), crosswalk derived
   relations (NCBI→Ensembl, xref→MONDO), and the unresolved-identifier output.
   Each crosswalk is its own `DerivedRelation` with its own limitation.
2. **Node attributes**: Open Targets `target`/`disease`/`molecule`, DrugCentral,
   OnSIDES vocabulary.
3. **Edge families** (one source relation per contributing file; adapters decode
   only): Open Targets, DisGeNET (built), Bgee, CTD, OnSIDES, Reactome, PrimeKG
   (PPI substitute). PrimeKG's `x_id` column mixes Entrez ids with DrugBank ids,
   so its gene-gene read needs a typed adapter rather than the auto-reader — the
   design records this rather than bending the relation to fit.
4. **Relation assignment as a declared relation**: a `DerivedRelation` that
   states the priority collapse and the conflict flag, with the limitation that
   the retained relation is one representative and the disagreement is preserved,
   not resolved.
5. **Provenance**: `sources.direct`/`indirect` end to end.
6. **Targets**: the file target is already declared (a researcher who diffs the
   records). Neo4j/MetaGraph only if the purpose later names those consumers.

## What this design changes from OptimusKG

The priority order, the mutually-exclusive groups, the species/aspect filters and
the name-based dedup are today hidden in pipeline code. Here each is either a
declared rule or a stated limitation (see `designs/RECOVERED-SEMANTICS.md`, the
divergence ledger). In particular the design does **not** use a name as identity.

## Evidence

```console
$ uv run pytest -q                          # 10 passed
$ uv run pyright                            # 0 errors, 0 warnings
$ uv run ekatlas check --project project    # Nodes (10), Edges (27), Bindings (60)
$ uv run ekatlas workflow --project project # compiles: duckdb + obo_json + prime_kg + reactome + ctd + core + file
$ uv run ekatlas run --project project      # wrote graph.jsonl: 323,787 nodes, 21,408,242 edges
$ uv run python ../designs/verify_evidence.py .
graph: ./build/graph.jsonl  (6.10 GB)
== families declared: 27 | total unresolved endpoints: 0 ==
RESULT: PASS
```

The build executes against the declared sources under `sources/` and writes the
declared `graph.jsonl`. Four decoders are project-local because the bundled
reader cannot read their formats: OBO-graph JSON (`go`, `hp`, `uberon`), the
PrimeKG quoted edge list, the headerless Reactome text, and the commented CTD
CSV.

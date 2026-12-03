# Unfolding PrimeKG to its primary sources

Read-only research: can the reproduction replace the **PrimeKG `kg.csv`** it uses for
the `gene_gene` family with the primary databases PrimeKG aggregated?

## Short answer

**Feasible technically, but not worth it for this reproduction.** The primaries are
public and openly licensed, but PrimeKG publishes **no PPI merge and no per-edge
source attribution**, so unfolding yields a *different* gene–gene edge set — not a
reproduction of PrimeKG's 642,150 rows nor of the pipeline source it stands in for.
The honest move is to keep `kg.csv`, which is the PPI source the PrimeKG and
OptimusKG manuscripts actually name, and which is the declared public stand-in for
the private PPI file. Unfolding is only the right call if the project's purpose
changes to "ship no composite aggregator".

## Direct inspection of the repositories

Both repos are open and were cloned and read directly (this is the primary evidence,
not a summary):

**PrimeKG** (`github.com/mims-harvard/PrimeKG`, MIT; HEAD `32a3818`, 2026-06-30 —
whose README now carries the note *"PrimeKG has been superseded by OptimusKG"*):

- `knowledge_graph/build_graph.ipynb` **reads** `data/ppi/protein_protein.csv`
  (columns `proteinA_entrezid`, `proteinB_entrezid`) and *hardcodes*
  `x_source = 'NCBI'` / `y_source = 'NCBI'` for every PPI endpoint. It never builds
  that file.
- `datasets/primary_data_resources.sh` downloads and processes **every** primary
  except PPI; for PPI it ends with literally `# Copy PPI data manually.` followed by
  `mkdir data/ppi`.
- `datasets/processing_scripts/` holds 18 processing scripts (bgee, ctd,
  drugbank_drug_drug, drugbank_drug_protein, drugcentral, go, hpo, mondo, ncbigene,
  reactome, sider, uberon, umls, …) — **none for PPI** (the only protein script is
  `drugbank_drug_protein.py`, i.e. drug→protein).
- The README's "Processing scripts / expected output" table has **no PPI row**, and
  states: *"We would be happy to share the intermediate processing datasets that were
  used to create PrimeKG on request."*

**OptimusKG** (the successor, the file we actually stand in for):

- `optimuskg/pipelines/bronze/nodes/ppi.py` **reads** `landing.ppi.protein_protein`
  and only prefixes `NCBIGene:` and splits the `databases` column.
- `conf/base/catalog/landing/ppi/protein_protein.yml` declares a `checksum` but **no
  `origin`** — a manually placed file with no retrieval.
- No PPI build or merge script exists anywhere in the repo.

So we *can* inspect both pipelines — and doing so confirms the gap precisely: the
PPI **input and its construction are the one part neither repo publishes**, while
every other relation's processing script is present. The `databases` per-edge
provenance OptimusKG expects exists only in its private landing file; the public
PrimeKG `kg.csv` flattens it away.

## What the artifact we hold exposes

`sources/primekg/kg.csv` is byte-identical to the published PrimeKG file (Dataverse
file `6180620`, **981,751,236 bytes, md5 `aac8191d4fbc5bf09cdf8c3c78b4e75f`**, matching
`MANIFEST.md`):

| | |
|---|---|
| data rows | **8,100,498** (30 relation names) |
| directed rows | 8,097,472; **4,048,764 distinct unordered pairs** (every pair is listed in both directions) |
| `protein_protein` rows | **642,150** → **18,354** Entrez ids, **321,075** distinct unordered pairs |
| columns | `relation, display_relation, x_index, x_id, x_type, x_name, x_source, y_index, y_id, y_type, y_name, y_source` |

**`x_source`/`y_source` is the node's identity namespace, not the contributing
database.** The distinct values are `NCBI, DrugBank, UBERON, GO, MONDO, HPO, REACTOME,
CTD, MONDO_grouped` — i.e. the database that *assigned the node id*. For PPI it is
`NCBI`/`NCBI` on 100% of rows. PrimeKG's own builder hardcodes this
(`build_graph.ipynb`: `df_prot_prot['x_source'] = 'NCBI'`). So the file can never tell
us which database contributed a given interaction — the central obstacle to unfolding
from this artifact alone.

## How PrimeKG is built, and its PPI primaries

PrimeKG integrates **20 primary resources** into 29 edge types. Its PPI section
(*Scientific Data* 2023, "Four sources of physical protein–protein interactions")
names exactly four:

1. **Menche et al. 2015** human interactome (the starting resource; itself a union of
   TRANSFAC, MINT+IntAct, CORUM, literature, metabolic, kinase–substrate, signalling):
   141,296 interactions / 13,460 proteins.
2. **BioGRID** (Oughtred et al. 2021).
3. **STRING** (Szklarczyk et al. 2021).
4. **HuRI / HI-union** (Luck et al. 2020).

The processed result is stated as **642,150 edges** — matching the file. But the
**merge is not reproducible from the public repo**: `build_graph.ipynb` reads one
pre-merged `data/ppi/protein_protein.csv`, and `primary_data_resources.sh` ends with
`# Copy PPI data manually`. No filtering or threshold logic is published.

The private file this stands in for is broader still: the pipeline's landing
`ppi.protein_protein` carries a **per-edge `databases` list** over a vocabulary of 22
sources (APID, BioGRID, BioPlex, CoFrac, ENCODE, HINT-binary/complex, HIPPIE,
HiUnion, InSIDER, InSTRUCT, IntAct, Interactome3D, InWeb, InnateDB, KinomeNetX,
LitBM17, MINT, PINA, PhosphoSP, QuBIC, SignaLink) — provenance that is absent from the
public `kg.csv` (and does not even list STRING). The private landing file is **not** in
the pipeline's public Dataverse release (41 parquet files, no landing CSV).

The **other** PrimeKG relations map to primaries the reproduction already reads
directly: drug_gene/drug_drug ← DrugBank; disease_gene ← DisGeNET;
disease_phenotype ← HPO; indication/contraindication ← DrugCentral; anatomy_protein ←
Bgee; GO ← gene2go/GO; pathway ← Reactome; disease_disease ← MONDO;
phenotype_phenotype ← HPO; anatomy_anatomy ← UBERON; exposure_* ← CTD. So the
unfolding question reduces to the single `gene_gene` family.

## Availability of the PPI primaries

| source | URL | licence | format |
|---|---|---|---|
| BioGRID | `https://downloads.thebiogrid.org/` | MIT | tab2 TSV (filter human physical) |
| STRING v12.0 | `https://stringdb-downloads.org/download/protein.links.v12.0/9606.protein.links.v12.0.txt.gz` (+ aliases) | CC BY 4.0 | TSV (~83 & ~20 MB) |
| HuRI / HI-union | `https://interactome-atlas.org/data/HI-union.tsv` | CC BY 4.0 | TSV |
| Menche 2015 | DOI 10.1126/science.1257601 (PMC4435741) | paper/supplement | **no stable data file** — must be re-extracted/rebuilt |

Already pinned under `sources/`: bgee, ctd, disgenet, drugcentral, gene_names, go,
hp, mondo, open_targets, onsides, orphanet, reactome, uberon — the primaries for every
non-PPI family. Notably the repo **already pins STRING v12.0** in
`reference/source-build/sources.csv`, so a STRING leg would need no new download.

## Recommendation

- **Keep PrimeKG `kg.csv` for `gene_gene`.** It is CC0, it is the PPI source the
  PrimeKG/OptimusKG manuscripts name, and it is the declared public stand-in for the
  private PPI file (see `source-parity.md`). Unfolding buys no parity and adds four
  licences plus a re-derivation.
- **Unfold only if the purpose changes to "no composite aggregators".** Then declare a
  new gene–gene relation from **STRING v12.0 + BioGRID (human physical) + HuRI/HI-union**
  (all machine-readable), skipping Menche (not cleanly downloadable), with its own
  purpose and limitation recording that the edge set differs from PrimeKG's 321,075
  unique pairs and from the pipeline source's 327,924 GEN–GEN edges.
- **Exact parity is unreachable as a source.** The only artifact carrying the real PPI
  provenance is the pipeline's private landing `ppi/protein_protein.csv`, which is not
  published; the pipeline's own `gene_gene.parquet` output exists on Dataverse
  (doi:10.7910/DVN/IYNGEV) but using a target's output as input is circular.

## Parity caveat

The pipeline labels this family's source **`PRIMEKG`**
(`silver/nodes/constants.py:47 Source.PRIMEKG`). Unfolding would change the
reproduction's source tag from `prime_kg` to the primaries' names — moving *away* from
the pipeline's named source. Under the recovery's own rules (provenance is declared
evidence, not a grade), the current declared substitution is the more faithful choice
while the goal is source parity.

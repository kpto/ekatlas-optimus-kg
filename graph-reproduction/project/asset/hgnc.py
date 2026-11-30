"""The HGNC approved-gene asset: the gene identity backbone."""

from pathlib import Path

from ekatlas import (
    Asset,
    AssetAuthority,
    AssetLayout,
    AssetOptions,
    AssetProfile,
    Claim,
    Limitation,
    Meaning,
    Purpose,
)


class HgNc(Asset):

    options = AssetOptions(
        name="hgnc_gene_names",
        version="current",
        profile=AssetProfile(
            subject="human gene nomenclature",
            coverage="approved gene symbols with NCBI and UniProt cross-references",
            authority=AssetAuthority.REFERENCE,
            basis="HGNC custom download",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(Path(__file__).parents[3] / "sources" / "gene_names"),
            format="csv",
            members={"gene_names": "gene_names.tsv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Supply the approved-gene register the graph's gene identity is built "
                "from.",
                limitations=(
                    Limitation(
                        "It carries nomenclature and cross-references, not associations."
                    ),
                ),
            ),
            claims=(Claim("The export lists one row per approved gene."),),
        ),
    )

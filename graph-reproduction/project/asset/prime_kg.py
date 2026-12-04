"""The PrimeKG asset: a heterogeneous typed edge list."""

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


class PrimeKg(Asset):

    options = AssetOptions(
        name="prime_kg",
        version="current",
        profile=AssetProfile(
            subject="heterogeneous biomedical edges",
            coverage="exposure, gene, disease and GO relations in one edge list",
            authority=AssetAuthority.PRIMARY,
            basis="PrimeKG kg.csv",
        ),
        layout=AssetLayout(
            kind="prime_kg",
            locator=str(Path(__file__).parents[3] / "sources" / "primekg"),
            format="prime_kg",
            members={"prime_kg_edges": "kg.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Supply the protein-interaction edges the gene-gene "
                "connection reads where no single-domain source publishes them.",
                limitations=(
                    Limitation(
                        "Its identifier columns mix accession spaces, so a "
                        "consumer must interpret each relation's endpoints in "
                        "their own space."
                    ),
                ),
            ),
            claims=(
                Claim("Each row asserts one typed edge between two named nodes."),
            ),
        ),
    )

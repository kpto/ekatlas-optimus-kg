"""The DisGeNET curated gene-disease asset: the first evidence source."""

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


class Disgenet(Asset):

    options = AssetOptions(
        name="disgenet_v7",
        version="7.0",
        profile=AssetProfile(
            subject="curated gene-disease associations",
            coverage="human gene-disease and gene-phenotype associations with scores",
            authority=AssetAuthority.PRIMARY,
            basis="DisGeNET v7 curated associations",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(Path(__file__).parents[3] / "sources" / "disgenet"),
            format="csv",
            members={
                "disgenet_associations": "curated_gene_disease_associations.tsv"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Supply the curated gene-disease associations the drug-disease "
                "triage reads as supporting evidence.",
                limitations=(
                    Limitation(
                        "Its scores are DisGeNET's own and are not comparable with any "
                        "other source's score."
                    ),
                ),
            ),
            claims=(
                Claim("Each row asserts one gene-disease or gene-phenotype claim."),
            ),
        ),
    )

"""The Reactome asset: pathway names and the pathway hierarchy."""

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


class Reactome(Asset):

    options = AssetOptions(
        name="reactome",
        version="current",
        profile=AssetProfile(
            subject="pathway identity and hierarchy",
            coverage="Reactome pathways across species and their parent relations",
            authority=AssetAuthority.PRIMARY,
            basis="Reactome pathway text releases",
        ),
        layout=AssetLayout(
            kind="reactome",
            locator=str(Path(__file__).parents[3] / "sources" / "reactome"),
            format="reactome",
            members={
                "reactome_pathways": "ReactomePathways.txt",
                "reactome_relations": "ReactomePathwaysRelation.txt",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Supply the pathway register and hierarchy the pathway and "
                "pathway-gene connections read.",
                limitations=(
                    Limitation(
                        "It lists pathways across every species, not only human "
                        "ones."
                    ),
                ),
            ),
            claims=(
                Claim("A pathway is identified by a Reactome stable identifier."),
            ),
        ),
    )

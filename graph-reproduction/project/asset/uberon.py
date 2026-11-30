"""The Uberon human-view OBO-graph asset."""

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


class Uberon(Asset):

    options = AssetOptions(
        name="uberon",
        version="2026-04-01",
        profile=AssetProfile(
            subject="human anatomy terms",
            coverage="Uberon and Cell Ontology classes with their parent relations",
            authority=AssetAuthority.REFERENCE,
            basis="Uberon human-view OBO-graph JSON release",
        ),
        layout=AssetLayout(
            kind="obo_json",
            locator=str(Path(__file__).parents[3] / "sources" / "uberon"),
            format="obo_json",
            members={
                "uberon_terms": "human-view.json",
                "uberon_relations": "human-view.json",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Supply the anatomical term identities, labels and hierarchy the "
                "anatomy record and anatomy-anatomy connection read.",
                limitations=(
                    Limitation(
                        "It carries anatomical classes, not a measured tissue "
                        "sample."
                    ),
                ),
            ),
            claims=(
                Claim("An anatomy term is identified by a UBERON or CL CURIE."),
            ),
        ),
    )

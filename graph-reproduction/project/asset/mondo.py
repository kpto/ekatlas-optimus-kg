"""The Mondo Disease Ontology OBO-graph asset."""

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


class Mondo(Asset):

    options = AssetOptions(
        name="mondo",
        version="2025-08-05",
        profile=AssetProfile(
            subject="disease classes and their cross-references",
            coverage="disease classes, definitions and stated cross-references",
            authority=AssetAuthority.REFERENCE,
            basis="Mondo disease ontology OBO-graph JSON release",
        ),
        layout=AssetLayout(
            kind="mondo_json",
            locator=str(Path(__file__).parents[3] / "sources" / "mondo"),
            format="mondo_json",
            members={"mondo_terms": "mondo.json"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Supply the disease class identities, labels and stated "
                "cross-references the disease record and the MeSH-keyed "
                "connection read.",
                limitations=(
                    Limitation(
                        "It states classes and their equivalences, not a disease's "
                        "presence in a patient or a population."
                    ),
                ),
            ),
            claims=(
                Claim("A disease class is identified by a Mondo CURIE."),
            ),
        ),
    )

"""The OnSIDES asset: labelled adverse drug reactions and their vocabularies."""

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


class Onsides(Asset):

    options = AssetOptions(
        name="onsides",
        version="3.1.0",
        profile=AssetProfile(
            subject="adverse drug reactions",
            coverage="labels with their ingredients and MedDRA adverse effects",
            authority=AssetAuthority.PRIMARY,
            basis="OnSIDES release",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(Path(__file__).parents[3] / "sources" / "onsides" / "extracted" / "csv"),
            format="csv",
            members={
                "onsides_high_confidence": "high_confidence.csv",
                "onsides_meddra_terms": "vocab_meddra_adverse_effect.csv",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Supply the ingredient-to-adverse-effect labels the drug-phenotype "
                "connection reads, with the vocabulary that names the effects.",
                limitations=(
                    Limitation(
                        "A label states an effect the label lists, not an observed "
                        "rate in a population."
                    ),
                ),
            ),
            claims=(
                Claim("Each ingredient identifier maps to a MedDRA adverse-effect "
                      "identifier."),
            ),
        ),
    )

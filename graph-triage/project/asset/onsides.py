"""The OnSIDES asset: the drug adverse-effect evidence source."""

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
            subject="drug adverse reactions",
            coverage=(
                "curated drug-ingredient to MedDRA adverse-effect pairs with their "
                "reference vocabularies"
            ),
            authority=AssetAuthority.DERIVED,
            basis="the OnSIDES high-confidence label-derived adverse reactions",
        ),
        layout=AssetLayout(
            kind="zip",
            locator=str(
                Path(__file__).parents[3] / "sources" / "onsides"
                / "onsides-v3.1.0.zip"
            ),
            format="zip",
            members={
                "onsides_adverse_effects": "csv/high_confidence.csv",
                "onsides_ingredients": "csv/vocab_rxnorm_ingredient.csv",
                "onsides_terms": "csv/vocab_meddra_adverse_effect.csv",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Supply the adverse reactions a drug ingredient is reported to "
                "cause, the triage reads as safety evidence.",
                limitations=(
                    Limitation(
                        "It is a label-derived signal, not an incidence or a causal "
                        "verdict."
                    ),
                    Limitation(
                        "The high-confidence subset is a curated slice of the full "
                        "product-label table, so it is not exhaustive."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One high-confidence row pairs one RxNorm ingredient with one "
                    "MedDRA adverse-effect term."
                ),
            ),
        ),
    )

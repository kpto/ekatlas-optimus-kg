"""The CTD chemical-exposure-event asset."""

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


class Ctd(Asset):

    options = AssetOptions(
        name="ctd_exposure_events",
        version="current",
        profile=AssetProfile(
            subject="chemical exposure events",
            coverage="human exposure events linking stressors to disease and phenotype",
            authority=AssetAuthority.PRIMARY,
            basis="CTD exposure events report",
        ),
        layout=AssetLayout(
            kind="ctd",
            locator=str(Path(__file__).parents[3] / "sources" / "ctd"),
            format="ctd",
            members={"ctd_exposure_events": "CTD_exposure_events.csv.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Supply the exposure events the exposure connections read, "
                "through the stressor, marker and outcome each event states.",
                limitations=(
                    Limitation(
                        "An exposure event is a study observation with a stressor "
                        "category, not a measured dose for an individual."
                    ),
                ),
            ),
            claims=(
                Claim("Each row asserts one exposure-outcome event with a MeSH "
                      "stressor identifier."),
            ),
        ),
    )

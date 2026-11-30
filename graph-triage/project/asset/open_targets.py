"""The Open Targets asset: the drug, disease and target evidence source."""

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


class OpenTargets(Asset):

    options = AssetOptions(
        name="open_targets",
        version="24.09",
        profile=AssetProfile(
            subject="drug, disease and target evidence",
            coverage=(
                "drug molecules, their indications, their mechanisms of action and "
                "the human targets they act on"
            ),
            authority=AssetAuthority.PRIMARY,
            basis="the Open Targets Platform parquet release",
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(Path(__file__).parents[3] / "sources" / "open_targets"),
            format="parquet",
            members={
                "open_targets_drugs": "drug_molecule/*.parquet",
                "open_targets_indications": "drug_indication/*.parquet",
                "open_targets_mechanisms": "drug_mechanism_of_action/*.parquet",
                "open_targets_targets": "target/*.parquet",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Supply the drug, disease and gene evidence the triage weighs as a "
                "mechanism or an indication.",
                limitations=(
                    Limitation(
                        "It states association and mechanism, not clinical benefit or "
                        "harm."
                    ),
                    Limitation(
                        "A disease identifier is stated as Open Targets writes it, "
                        "across the EFO, MONDO and HP namespaces; the graph does not "
                        "crosswalk them to one ontology."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One drug molecule row carries one ChEMBL identifier and its "
                    "indications, mechanisms and targets."
                ),
            ),
        ),
    )

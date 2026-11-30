"""The DrugCentral PostgreSQL dump: drug structures and their external ids."""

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


class Drugcentral(Asset):

    options = AssetOptions(
        name="drugcentral",
        version="2023-11-01",
        profile=AssetProfile(
            subject="drug structures and identifiers",
            coverage="structural and descriptor properties of drugs with external ids",
            authority=AssetAuthority.REFERENCE,
            basis="DrugCentral PostgreSQL dump",
        ),
        layout=AssetLayout(
            kind="drugcentral_dump",
            locator=str(Path(__file__).parents[3] / "sources" / "drugcentral"),
            format="drugcentral_dump",
            members={
                "drugcentral_structures": "drugcentral_dump.sql.gz",
                "drugcentral_identifiers": "drugcentral_dump.sql.gz",
                "drugcentral_omop_relationships": "drugcentral_dump.sql.gz",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Supply the structural descriptors, external identifiers and "
                "clinical relationships the drug record and its connections are "
                "enriched with.",
                limitations=(
                    Limitation(
                        "The dump is a PostgreSQL archive; only the structures, "
                        "identifier and omop_relationship tables are read, and a row "
                        "the dump marks absent supplies no value."
                    ),
                ),
            ),
            claims=(
                Claim("Each structures row describes one DrugCentral structure, "
                      "each identifier row maps one structure to one external id, "
                      "and each omop_relationship row states one clinical "
                      "relationship of one structure."),
            ),
        ),
    )

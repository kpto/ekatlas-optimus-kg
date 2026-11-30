"""The Bgee expression-call asset: anatomy-to-gene expression calls."""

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


class Bgee(Asset):

    options = AssetOptions(
        name="bgee",
        version="15.2",
        profile=AssetProfile(
            subject="anatomy-gene expression calls",
            coverage="human expression calls across anatomical entities",
            authority=AssetAuthority.PRIMARY,
            basis="Bgee advanced expression calls",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(Path(__file__).parents[3] / "sources" / "bgee"),
            format="csv",
            members={"bgee_expression": "Homo_sapiens_expr_advanced.tsv.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Supply the expression calls the anatomy-gene connection reads.",
                limitations=(
                    Limitation(
                        "A call is an integrated present/absent assertion, not a "
                        "measured level."
                    ),
                ),
            ),
            claims=(
                Claim("Each row asserts one expression call for one gene in one "
                      "anatomical entity."),
            ),
        ),
    )

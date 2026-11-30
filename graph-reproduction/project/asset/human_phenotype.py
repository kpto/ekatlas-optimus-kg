"""The Human Phenotype Ontology OBO-graph asset."""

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


class HumanPhenotype(Asset):

    options = AssetOptions(
        name="human_phenotype",
        version="2025-05-06",
        profile=AssetProfile(
            subject="human phenotypic features",
            coverage="HPO classes and their parent relations",
            authority=AssetAuthority.REFERENCE,
            basis="HPO OBO-graph JSON release",
        ),
        layout=AssetLayout(
            kind="obo_json",
            locator=str(Path(__file__).parents[3] / "sources" / "hp"),
            format="obo_json",
            members={
                "hp_terms": "hp-full.json",
                "hp_relations": "hp-full.json",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Supply the phenotype term identities, labels and hierarchy the "
                "phenotype record and phenotype-phenotype connection read.",
                limitations=(
                    Limitation(
                        "It carries phenotype classes, not their presence in a "
                        "patient or a disease."
                    ),
                ),
            ),
            claims=(
                Claim("A phenotype is identified by an HPO CURIE."),
            ),
        ),
    )

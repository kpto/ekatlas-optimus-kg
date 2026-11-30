"""The Gene Ontology OBO-graph asset: terms in the three namespaces and their is_a edges."""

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


class GeneOntology(Asset):

    options = AssetOptions(
        name="gene_ontology",
        version="2025-07-22",
        profile=AssetProfile(
            subject="gene ontology terms",
            coverage="classes across the process, component and function namespaces",
            authority=AssetAuthority.REFERENCE,
            basis="GO plus OBO-graph JSON release",
        ),
        layout=AssetLayout(
            kind="obo_json",
            locator=str(Path(__file__).parents[3] / "sources" / "go"),
            format="obo_json",
            members={
                "go_terms": "go-plus.json",
                "go_relations": "go-plus.json",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Supply the term identities, labels and namespaces and the is_a "
                "hierarchy the process, component and function records read.",
                limitations=(
                    Limitation(
                        "It carries ontology structure, not gene annotations or "
                        "measured activity."
                    ),
                ),
            ),
            claims=(
                Claim("A term is identified by a GO CURIE and states one namespace."),
            ),
        ),
    )

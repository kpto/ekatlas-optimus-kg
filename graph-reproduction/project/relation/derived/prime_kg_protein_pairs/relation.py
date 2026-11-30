"""One row per protein interaction with both endpoints in the canonical space."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)

from project.relation.derived.prime_kg_protein_pairs._rows import ProteinPairs

rows = ProteinPairs.row_source()


class PrimeKgProteinPairs(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="prime_kg_protein_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per interaction and resolved endpoints",
                identity=("x_gene_id", "y_gene_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each protein interaction with both genes expressed in the "
                    "graph's canonical identity space, so it meets a DisGeNET or "
                    "Open Targets gene on the same node.",
                    limitations=(
                        Limitation(
                            "A gene the crosswalk does not cover keeps its Entrez "
                            "identifier and so does not join the Ensembl-keyed genes."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one PrimeKG protein interaction whose endpoints "
                        "are keyed canonically where the crosswalk resolves them."
                    ),
                ),
            ),
        ),
    )

    x_gene_id = computed_field(
        rows.shape.x_gene_id,
        definition=FieldDefinition("The canonical source gene identifier."),
        meaning=Omitted,
    )
    x_name = computed_field(
        rows.shape.x_name,
        definition=FieldDefinition("The source gene name PrimeKG states."),
        meaning=Omitted,
    )
    y_gene_id = computed_field(
        rows.shape.y_gene_id,
        definition=FieldDefinition("The canonical target gene identifier."),
        meaning=Omitted,
    )
    y_name = computed_field(
        rows.shape.y_name,
        definition=FieldDefinition("The target gene name PrimeKG states."),
        meaning=Omitted,
    )

"""The PrimeKG edge-list source relation."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.prime_kg import PrimeKg


class PrimeKgEdges(SourceRelation[PrimeKg]):
    options = SourceRelationOptions(
        name="prime_kg_edges",
        contract=Contract(
            definition=Definition(
                grain="one row per PrimeKG edge",
                identity=("relation", "x_id", "y_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the typed edges the gene-gene and exposure "
                    "connections read.",
                    limitations=(
                        Limitation(
                            "An identifier column mixes accession spaces and can "
                            "hold an internal node number; each relation states "
                            "which space its endpoints use."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row asserts one edge of one relation between two "
                          "named nodes."),
                ),
            ),
        ),
    )

    relation: Field[str] = field(
        definition=FieldDefinition("The PrimeKG relation name."),
        meaning=Omitted,
    )
    display_relation: Field[str] = field(
        definition=FieldDefinition("The human-readable relation label."),
        meaning=Omitted,
    )
    x_id: Field[str] = field(
        definition=FieldDefinition("The source endpoint identifier."),
        meaning=Omitted,
    )
    x_type: Field[str] = field(
        definition=FieldDefinition("The source endpoint type."),
        meaning=Omitted,
    )
    x_name: Field[str] = field(
        definition=FieldDefinition("The source endpoint name."),
        meaning=Omitted,
    )
    y_id: Field[str] = field(
        definition=FieldDefinition("The target endpoint identifier."),
        meaning=Omitted,
    )
    y_type: Field[str] = field(
        definition=FieldDefinition("The target endpoint type."),
        meaning=Omitted,
    )
    y_name: Field[str] = field(
        definition=FieldDefinition("The target endpoint name."),
        meaning=Omitted,
    )

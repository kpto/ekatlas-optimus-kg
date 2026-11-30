"""The Uberon human-view relation source relation."""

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

from project.asset.uberon import Uberon


class UberonRelations(SourceRelation[Uberon]):
    options = SourceRelationOptions(
        name="uberon_relations",
        contract=Contract(
            definition=Definition(
                grain="one row per Uberon edge",
                identity=("sub", "pred", "obj"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the asserted is_a edges the anatomy hierarchy reads.",
                    limitations=(
                        Limitation(
                            "The predicate is kept as stated; part_of and other "
                            "relations are not collapsed into is_a here."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row asserts one edge between two classes."),
                ),
            ),
        ),
    )

    subject: Field[str] = field(
        name="sub",
        definition=FieldDefinition("The subject class CURIE."),
        meaning=Omitted,
    )
    pred: Field[str] = field(
        definition=FieldDefinition("The asserted predicate."),
        meaning=Omitted,
    )
    obj: Field[str] = field(
        definition=FieldDefinition("The object class CURIE."),
        meaning=Omitted,
    )

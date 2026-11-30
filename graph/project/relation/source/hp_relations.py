"""The Human Phenotype Ontology relation source relation."""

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

from project.asset.human_phenotype import HumanPhenotype


class HpRelations(SourceRelation[HumanPhenotype]):
    options = SourceRelationOptions(
        name="hp_relations",
        contract=Contract(
            definition=Definition(
                grain="one row per HPO edge",
                identity=("sub", "pred", "obj"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the asserted is_a edges the phenotype hierarchy reads.",
                    limitations=(
                        Limitation(
                            "The predicate is kept as stated; only is_a is a "
                            "phenotype-hierarchy edge."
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

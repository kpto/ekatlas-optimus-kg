"""The Gene Ontology relation source relation: the asserted edges between classes."""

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

from project.asset.gene_ontology import GeneOntology


class GoRelations(SourceRelation[GeneOntology]):
    options = SourceRelationOptions(
        name="go_relations",
        contract=Contract(
            definition=Definition(
                grain="one row per GO edge",
                identity=("sub", "pred", "obj"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the asserted edges the process, component and "
                    "function hierarchies read.",
                    limitations=(
                        Limitation(
                            "The predicate is kept as the ontology states it; "
                            "the edge's namespace is not on the row."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row asserts one edge between two GO classes."),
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

"""The Bgee expression-call source relation."""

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

from project.asset.bgee import Bgee


class BgeeExpression(SourceRelation[Bgee]):
    options = SourceRelationOptions(
        name="bgee_expression",
        contract=Contract(
            definition=Definition(
                grain="one row per gene and anatomical entity call",
                identity=("Gene ID", "Anatomical entity ID"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the expression calls the anatomy-gene connection reads.",
                    limitations=(
                        Limitation(
                            "The call integrates evidence; it does not carry the "
                            "underlying measurements."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row states whether one gene is expressed in one "
                        "anatomical entity."
                    ),
                ),
            ),
        ),
    )

    gene_id: Field[str] = field(
        name="Gene ID",
        definition=FieldDefinition("The Ensembl gene identifier."),
        meaning=Omitted,
    )
    gene_name: Field[str] = field(
        name="Gene name",
        definition=FieldDefinition("The gene symbol stated."),
        meaning=Omitted,
    )
    anatomy_id: Field[str] = field(
        name="Anatomical entity ID",
        definition=FieldDefinition("The UBERON or CL identifier."),
        meaning=Omitted,
    )
    anatomy_name: Field[str] = field(
        name="Anatomical entity name",
        definition=FieldDefinition("The anatomical entity label stated."),
        meaning=Omitted,
    )
    expression: Field[str] = field(
        name="Expression",
        definition=FieldDefinition(
            "The call: present or absent, or blank when no call is made."
        ),
        meaning=Omitted,
    )
    call_quality: Field[str] = field(
        name="Call quality",
        definition=FieldDefinition("The call-quality label stated."),
        meaning=Omitted,
    )
    expression_rank: Field[str] = field(
        name="Expression rank",
        definition=FieldDefinition("The expression rank stated."),
        meaning=Omitted,
    )

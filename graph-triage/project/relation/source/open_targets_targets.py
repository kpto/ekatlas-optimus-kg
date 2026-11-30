"""The Open Targets target source relation."""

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

from project.asset.open_targets import OpenTargets


class OpenTargetsTargets(SourceRelation[OpenTargets]):
    options = SourceRelationOptions(
        name="open_targets_targets",
        contract=Contract(
            definition=Definition(
                grain="one row per gene target",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Name the gene targets the mechanisms act on, keyed by their "
                    "Ensembl identifier.",
                    limitations=(
                        Limitation(
                            "The symbol is Open Targets' approved symbol, which is "
                            "not unique across identifiers."
                        ),
                    ),
                ),
                claims=(Claim("One row is one gene target."),),
            ),
        ),
    )

    id: Field[str] = field(
        name="id",
        definition=FieldDefinition("The Ensembl gene identifier Open Targets states."),
        meaning=Omitted,
    )
    approved_symbol: Field[str] = field(
        name="approvedSymbol",
        definition=FieldDefinition("The approved gene symbol Open Targets states."),
        meaning=Omitted,
    )

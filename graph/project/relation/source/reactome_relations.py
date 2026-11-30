"""The Reactome pathway-relation source relation."""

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

from project.asset.reactome import Reactome


class ReactomeRelations(SourceRelation[Reactome]):
    options = SourceRelationOptions(
        name="reactome_relations",
        contract=Contract(
            definition=Definition(
                grain="one row per pathway parent and child",
                identity=("parent_id", "child_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the pathway hierarchy the pathway-pathway connection "
                    "reads.",
                    limitations=(
                        Limitation(
                            "A relation is a containment in the Reactome tree, "
                            "not a temporal order."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row states one parent pathway and one child pathway."),
                ),
            ),
        ),
    )

    parent_id: Field[str] = field(
        definition=FieldDefinition("The parent pathway stable identifier."),
        meaning=Omitted,
    )
    child_id: Field[str] = field(
        definition=FieldDefinition("The child pathway stable identifier."),
        meaning=Omitted,
    )

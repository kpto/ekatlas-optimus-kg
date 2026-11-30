"""The Reactome pathway-register source relation."""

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


class ReactomePathways(SourceRelation[Reactome]):
    options = SourceRelationOptions(
        name="reactome_pathways",
        contract=Contract(
            definition=Definition(
                grain="one row per Reactome pathway",
                identity=("stable_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the pathway identities and names the pathway record "
                    "reads.",
                    limitations=(
                        Limitation(
                            "The file covers every species; species is stated per "
                            "row, not filtered here."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row names one pathway and the species it belongs to."),
                ),
            ),
        ),
    )

    stable_id: Field[str] = field(
        definition=FieldDefinition("The Reactome stable identifier."),
        meaning=Omitted,
    )
    name: Field[str] = field(
        definition=FieldDefinition("The pathway name."),
        meaning=Omitted,
    )
    species: Field[str] = field(
        definition=FieldDefinition("The species the pathway belongs to."),
        meaning=Omitted,
    )

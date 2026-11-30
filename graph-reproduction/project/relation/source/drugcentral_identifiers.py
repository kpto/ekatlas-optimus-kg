"""The DrugCentral identifier source relation: one external id per structure."""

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

from project.asset.drugcentral import Drugcentral


class DrugcentralIdentifiers(SourceRelation[Drugcentral]):
    options = SourceRelationOptions(
        name="drugcentral_identifiers",
        contract=Contract(
            definition=Definition(
                grain="one row per structure and external identifier",
                identity=("struct_id", "id_type", "identifier"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the external identifiers the drug record is crosswalked "
                    "on.",
                    limitations=(
                        Limitation(
                            "One structure may state several identifiers of one "
                            "namespace; the mapping is many-to-many."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row maps one structure to one external identifier."),
                ),
            ),
        ),
    )

    struct_id: Field[str] = field(
        definition=FieldDefinition("The DrugCentral structure identifier."),
        meaning=Omitted,
    )
    id_type: Field[str] = field(
        definition=FieldDefinition("The identifier namespace stated."),
        meaning=Omitted,
    )
    identifier: Field[str] = field(
        definition=FieldDefinition("The external identifier stated."),
        meaning=Omitted,
    )

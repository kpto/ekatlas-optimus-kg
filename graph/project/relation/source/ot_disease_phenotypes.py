"""The Open Targets disease-phenotype source relation."""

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

from project.asset.opentargets import OpenTargets


class OpenTargetsDiseasePhenotypes(SourceRelation[OpenTargets]):
    options = SourceRelationOptions(
        name="ot_disease_phenotypes",
        contract=Contract(
            definition=Definition(
                grain="one row per disease and phenotype",
                identity=("disease", "phenotype"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the disease-phenotype pairs the disease-phenotype "
                    "connection reads.",
                    limitations=(
                        Limitation(
                            "The qualifier and frequency of an assertion are not "
                            "carried here."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row asserts one phenotype in one disease."),
                ),
            ),
        ),
    )

    disease: Field[str] = field(
        definition=FieldDefinition("The disease identifier."),
        meaning=Omitted,
    )
    phenotype: Field[str] = field(
        definition=FieldDefinition("The HPO phenotype identifier."),
        meaning=Omitted,
    )

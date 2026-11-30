"""The Open Targets disease-phenotype source relation."""

from ekatlas import (
    Array,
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
    Struct,
    field,
)

from project.asset.opentargets import OpenTargets


class PhenotypeEvidence(Struct):
    aspect: Field[str] = field(
        definition=FieldDefinition("The phenotype aspect the source states."),
        meaning=Omitted,
    )
    bio_curation: Field[str] = field(
        name="bioCuration",
        definition=FieldDefinition("The bio-curation label the source states."),
        meaning=Omitted,
    )
    evidence_type: Field[str] = field(
        name="evidenceType",
        definition=FieldDefinition("The evidence type the source states."),
        meaning=Omitted,
    )
    frequency: Field[str] = field(
        definition=FieldDefinition("The frequency the source states."),
        meaning=Omitted,
    )
    modifiers: Field[Array[str]] = field(
        definition=FieldDefinition("The modifiers the source states."),
        meaning=Omitted,
    )
    onset: Field[Array[str]] = field(
        definition=FieldDefinition("The onset terms the source states."),
        meaning=Omitted,
    )
    qualifier_not: Field[bool] = field(
        name="qualifierNot",
        definition=FieldDefinition("Whether the source negates the qualifier."),
        meaning=Omitted,
    )
    references: Field[Array[str]] = field(
        definition=FieldDefinition("The reference identifiers the source states."),
        meaning=Omitted,
    )
    sexes: Field[str] = field(
        name="sex",
        definition=FieldDefinition("The sex the source states."),
        meaning=Omitted,
    )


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
    evidence: Field[Array[PhenotypeEvidence]] = field(
        definition=FieldDefinition(
            "The evidence statements the platform gives for the pair."
        ),
        meaning=Omitted,
    )

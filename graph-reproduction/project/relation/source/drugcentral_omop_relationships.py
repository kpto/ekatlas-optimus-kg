"""The DrugCentral clinical-relationship source relation."""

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


class DrugcentralOmopRelationships(SourceRelation[Drugcentral]):
    options = SourceRelationOptions(
        name="drugcentral_omop_relationships",
        contract=Contract(
            definition=Definition(
                grain="one row per structure and clinical relationship",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the clinical relationships DrugCentral states for each "
                    "structure, for the drug-disease and drug-phenotype connections.",
                    limitations=(
                        Limitation(
                            "A relationship is a DrugCentral assertion about a use "
                            "or risk, not an approved label or an observed outcome."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row pairs one structure with one UMLS concept under "
                          "one relationship name."),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=FieldDefinition("The DrugCentral relationship identifier."),
        meaning=Omitted,
    )
    struct_id: Field[str] = field(
        definition=FieldDefinition("The DrugCentral structure identifier."),
        meaning=Omitted,
    )
    concept_id: Field[str] = field(
        definition=FieldDefinition("The numeric concept identifier stated."),
        meaning=Omitted,
    )
    relationship_name: Field[str] = field(
        definition=FieldDefinition("The relationship name stated."),
        meaning=Omitted,
    )
    concept_name: Field[str] = field(
        definition=FieldDefinition("The concept name stated."),
        meaning=Omitted,
    )
    umls_cui: Field[str] = field(
        definition=FieldDefinition("The UMLS concept identifier stated."),
        meaning=Omitted,
    )
    snomed_full_name: Field[str] = field(
        definition=FieldDefinition("The SNOMED full name stated."),
        meaning=Omitted,
    )
    cui_semantic_type: Field[str] = field(
        definition=FieldDefinition("The UMLS semantic type stated."),
        meaning=Omitted,
    )
    snomed_concept_id: Field[str] = field(
        name="snomed_conceptid",
        definition=FieldDefinition("The SNOMED concept identifier stated."),
        meaning=Omitted,
    )

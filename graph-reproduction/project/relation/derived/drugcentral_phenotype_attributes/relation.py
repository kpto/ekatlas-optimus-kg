"""The DrugCentral concept attributes of each canonical phenotype."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)

from project.modules.aggregate_concept_attributes import (
    aggregate_concept_attributes,
)
from project.relation.derived.drugcentral_phenotype_attributes._rows import (
    PhenotypeConceptRows,
)

concepts = PhenotypeConceptRows.row_source()

rows = aggregate_concept_attributes(concepts)


class DrugcentralPhenotypeAttributes(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="drugcentral_phenotype_attributes",
        contract=Contract(
            definition=Definition(
                grain="one row per canonical phenotype",
                identity=("node_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the UMLS concept identifiers, concept names, SNOMED "
                    "identifiers and names and UMLS semantic types the archive "
                    "states for a canonical phenotype, for a consumer that reads the "
                    "phenotype record's clinical vocabulary.",
                    limitations=(
                        Limitation(
                            "It covers only the relationships whose concept states "
                            "a UMLS cross-reference the HPO release resolves; a "
                            "phenotype whose concepts the crosswalk does not cover "
                            "carries none of these attributes."
                        ),
                        Limitation(
                            "A value is a vocabulary attribute the archive states "
                            "about a concept, not a definition of the phenotype."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row states, for one canonical phenotype, the distinct "
                        "concept numbers, concept names and SNOMED identifiers and "
                        "names the archive's relationships state, its UMLS concept "
                        "identifier and its UMLS semantic type."
                    ),
                ),
            ),
        ),
    )

    node_id = computed_field(
        rows.shape.node_id,
        definition=FieldDefinition("The canonical phenotype identifier."),
        meaning=Omitted,
    )
    umls_cui = computed_field(
        rows.shape.umls_cui,
        definition=FieldDefinition(
            "The UMLS concept identifier the archive states."
        ),
        meaning=Omitted,
    )
    concept_ids = computed_field(
        rows.shape.concept_ids,
        definition=FieldDefinition("The UMLS concept numbers the archive states."),
        meaning=Omitted,
    )
    concept_names = computed_field(
        rows.shape.concept_names,
        definition=FieldDefinition("The concept names the archive states."),
        meaning=Omitted,
    )
    snomed_full_names = computed_field(
        rows.shape.snomed_full_names,
        definition=FieldDefinition(
            "The SNOMED fully specified names the archive states."
        ),
        meaning=Omitted,
    )
    cui_semantic_type = computed_field(
        rows.shape.cui_semantic_type,
        definition=FieldDefinition("The UMLS semantic type the archive states."),
        meaning=Omitted,
    )
    snomed_concept_ids = computed_field(
        rows.shape.snomed_concept_ids,
        definition=FieldDefinition(
            "The SNOMED concept identifiers the archive states."
        ),
        meaning=Omitted,
    )

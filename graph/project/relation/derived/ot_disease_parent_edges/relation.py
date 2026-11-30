"""One row per disease and its parent disease."""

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

from project.relation.source.ot_diseases import OpenTargetsDiseases

diseases = OpenTargetsDiseases.row_source()


class OpenTargetsDiseaseParentEdges(DerivedRelation(diseases)):
    options = DerivedRelationOptions(
        name="ot_disease_parent_edges",
        contract=Contract(
            definition=Definition(
                grain="one row per disease and parent disease",
                identity=("disease_id", "parent_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the parent each disease states as a disease-parent row, "
                    "for the disease-disease connection.",
                    limitations=(
                        Limitation(
                            "The parent link is a classification within the "
                            "ontology, not a cross-domain association."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row names one disease and one of its parents."),
                ),
            ),
        ),
    )

    disease_id = computed_field(
        diseases.shape.id,
        definition=FieldDefinition("The disease identifier."),
        meaning=Omitted,
    )
    parent_id = computed_field(
        diseases.shape.parents.alter_rows().expand(),
        definition=FieldDefinition("The parent disease identifier."),
        meaning=Omitted,
    )

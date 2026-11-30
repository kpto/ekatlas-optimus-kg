"""Expand each disease's cross-references to one row per reference."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.relation.source.ot_diseases import OpenTargetsDiseases

diseases = OpenTargetsDiseases.row_source()


class DiseaseMeshCrossReferences(Stage(diseases)):
    options = StageOptions(
        name="disease_mesh_cross_references",
        definition=Definition(
            grain="one row per disease and cross-reference",
            identity=("disease_id", "xref"),
        ),
    )

    disease_id = computed_field(diseases.shape.id, meaning=Omitted)
    xref = computed_field(
        diseases.shape.db_xrefs.alter_rows().expand(), meaning=Omitted
    )

"""One row per disease whose cross-references state a MeSH identifier."""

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

from project.relation.derived.disease_mesh_identity._xrefs import (
    DiseaseMeshCrossReferences,
)

xrefs = DiseaseMeshCrossReferences.row_source()

rows = xrefs.where(
    lambda row: row.xref.before_separator(":").equals("MESH").or_(
        row.xref.before_separator(":").equals("MeSH")
    )
)


class DiseaseMeshIdentity(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="disease_mesh_identity",
        contract=Contract(
            definition=Definition(
                grain="one row per disease and its MeSH cross-reference",
                identity=("mesh_id", "disease_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the disease equivalences that join a MeSH-keyed source to "
                    "an Open Targets-keyed one, for a consumer that must connect an "
                    "exposure outcome to the disease record.",
                    limitations=(
                        Limitation(
                            "It is only as complete and as correct as the release's "
                            "cross-references; a disease the release does not "
                            "cross-reference keeps its native identifier."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "A MeSH cross-reference the release states for a disease is "
                        "an identity statement: that descriptor denotes that disease."
                    ),
                ),
            ),
        ),
    )

    mesh_id = computed_field(
        rows.shape.xref.after_separator(":"),
        definition=FieldDefinition("The MeSH descriptor identifier the xref states."),
        meaning=Omitted,
    )
    disease_id = computed_field(
        rows.shape.disease_id,
        definition=FieldDefinition("The Open Targets disease identifier."),
        meaning=Omitted,
    )

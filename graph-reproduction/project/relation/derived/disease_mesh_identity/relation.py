"""One row per disease class whose cross-references state a MeSH identifier."""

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
    ).and_(row.deprecated.default_to(False).not_())
)


class DiseaseMeshIdentity(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="disease_mesh_identity",
        contract=Contract(
            definition=Definition(
                grain="one row per disease class and its MeSH cross-reference",
                identity=("mesh_id", "disease_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the disease equivalences that join a MeSH-keyed source to "
                    "the disease class it denotes, for a consumer that must connect "
                    "an exposure outcome to the disease record.",
                    limitations=(
                        Limitation(
                            "It is only as complete and as correct as the "
                            "ontology's stated cross-references; a disease the "
                            "ontology does not cross-reference keeps its native "
                            "identifier."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "A MeSH cross-reference the ontology states for a disease "
                        "class is an identity statement: that descriptor denotes "
                        "that class."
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
        definition=FieldDefinition("The disease class identifier."),
        meaning=Omitted,
    )

"""One row per disease whose cross-references state a UMLS identifier."""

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

from project.relation.derived.disease_identity._xrefs import DiseaseCrossReferences

xrefs = DiseaseCrossReferences.row_source()

rows = xrefs.where(
    lambda row: row.xref.before_separator(":").equals("UMLS")
)


class DiseaseIdentity(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="disease_identity",
        contract=Contract(
            definition=Definition(
                grain="one row per disease and its UMLS cross-reference",
                identity=("umls_id", "disease_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the disease equivalences the disease record and its "
                    "connections merge on, for a consumer that must join a "
                    "UMLS-keyed source to an Open Targets-keyed one.",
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
                        "A UMLS cross-reference the release states for a disease is "
                        "an identity statement: that identifier denotes that "
                        "disease."
                    ),
                ),
            ),
        ),
    )

    umls_id = computed_field(
        rows.shape.xref.after_separator(":"),
        definition=FieldDefinition("The UMLS concept identifier the xref states."),
        meaning=Omitted,
    )
    disease_id = computed_field(
        rows.shape.disease_id,
        definition=FieldDefinition("The Open Targets disease identifier."),
        meaning=Omitted,
    )

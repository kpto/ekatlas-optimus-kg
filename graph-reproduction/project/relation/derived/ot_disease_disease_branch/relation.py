"""One row per Open Targets disease the register states in its own namespace."""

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

# The platform states phenotype, process and anatomy concepts in the same register
# under their own namespaces; this relation is the disease partition, so those
# three namespaces are excluded here and read by the phenotype, process and
# anatomy records.
rows = diseases.where(
    lambda row: row.id.alter_rows().drop_null()
    .before_separator("_").equals("HP").not_()
    .and_(
        row.id.alter_rows().drop_null()
        .before_separator("_").equals("GO").not_()
    )
    .and_(
        row.id.alter_rows().drop_null()
        .before_separator("_").equals("UBERON").not_()
    )
)


class OpenTargetsDiseaseDiseaseBranch(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="ot_disease_disease_branch",
        contract=Contract(
            definition=Definition(
                grain="one row per Open Targets disease in the disease namespace",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the disease branch of the Open Targets disease register: "
                    "the concepts the platform states outside the phenotype, process "
                    "and anatomy namespaces, for the disease record.",
                    limitations=(
                        Limitation(
                            "The platform states the phenotype, process and anatomy "
                            "branches in the same register; those rows are read by "
                            "the record that owns their namespace."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "A disease the platform states outside the phenotype, "
                        "process and anatomy namespaces is a disease concept."
                    ),
                ),
            ),
        ),
    )

    id = computed_field(
        rows.shape.id,
        definition=FieldDefinition("The Open Targets disease identifier."),
        meaning=Omitted,
    )
    name = computed_field(
        rows.shape.name,
        definition=FieldDefinition("The disease display name."),
        meaning=Omitted,
    )
    description = computed_field(
        rows.shape.description,
        definition=FieldDefinition("The disease description the platform states."),
        meaning=Omitted,
    )
    code = computed_field(
        rows.shape.code,
        definition=FieldDefinition("The disease code the platform states."),
        meaning=Omitted,
    )
    db_xrefs = computed_field(
        rows.shape.db_xrefs,
        definition=FieldDefinition(
            "The cross-references the platform states, each a namespace and id."
        ),
        meaning=Omitted,
    )
    synonyms = computed_field(
        rows.shape.synonyms,
        definition=FieldDefinition("The synonym groups the platform states."),
        meaning=Omitted,
    )
    obsolete_terms = computed_field(
        rows.shape.obsolete_terms,
        definition=FieldDefinition("The obsolete terms the platform states."),
        meaning=Omitted,
    )
    obsolete_xrefs = computed_field(
        rows.shape.obsolete_xrefs,
        definition=FieldDefinition(
            "The obsolete cross-references the platform states."
        ),
        meaning=Omitted,
    )
    therapeutic_areas = computed_field(
        rows.shape.therapeutic_areas,
        definition=FieldDefinition("The therapeutic areas the platform states."),
        meaning=Omitted,
    )

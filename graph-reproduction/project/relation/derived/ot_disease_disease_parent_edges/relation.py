"""One row per disease concept and its stated parent disease concept."""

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

from project.relation.derived.ot_disease_parent_edges.relation import (
    OpenTargetsDiseaseParentEdges,
)

parents = OpenTargetsDiseaseParentEdges.row_source()

# The platform states phenotype and process concepts with parent links in the
# same table; this relation is the disease partition, so a phenotype child and a
# process child or parent are read by the connection that owns its namespace.
rows = parents.where(
    lambda row: row.disease_id.alter_rows().drop_null()
    .before_separator("_").equals("HP").not_()
    .and_(
        row.disease_id.alter_rows().drop_null()
        .before_separator("_").equals("GO").not_()
    )
    .and_(
        row.parent_id.before_separator("_").equals("GO").not_()
    )
)


class OpenTargetsDiseaseDiseaseParentEdges(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="ot_disease_disease_parent_edges",
        contract=Contract(
            definition=Definition(
                grain="one row per disease concept and parent disease concept",
                identity=("disease_id", "parent_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the parent each disease concept states as a "
                    "disease-parent row, for the disease-disease connection.",
                    limitations=(
                        Limitation(
                            "The platform states phenotype and process concepts in "
                            "the same table; a phenotype child and a process child "
                            "or parent are read by the connection that owns their "
                            "namespace."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "A parent link whose child is outside the phenotype and "
                        "process namespaces is a disease classification."
                    ),
                ),
            ),
        ),
    )

    disease_id = computed_field(
        parents.shape.disease_id,
        definition=FieldDefinition("The disease identifier."),
        meaning=Omitted,
    )
    parent_id = computed_field(
        parents.shape.parent_id,
        definition=FieldDefinition("The parent disease identifier."),
        meaning=Omitted,
    )

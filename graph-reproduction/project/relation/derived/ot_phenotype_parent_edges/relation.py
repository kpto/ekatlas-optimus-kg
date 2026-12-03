"""One row per phenotype concept and its stated parent phenotype concept."""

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

rows = parents.where(
    lambda row: row.disease_id.alter_rows().drop_null()
    .before_separator("_").equals("HP")
    .and_(
        row.parent_id.before_separator("_").equals("HP")
    )
)


class OpenTargetsPhenotypeParentEdges(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="ot_phenotype_parent_edges",
        contract=Contract(
            definition=Definition(
                grain="one row per phenotype concept and parent phenotype concept",
                identity=("phenotype_id", "parent_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the parent each phenotype concept states as a "
                    "phenotype-parent row, the hierarchy the HPO release omits, so "
                    "a consumer follows a phenotype to its parent from the platform "
                    "too.",
                    limitations=(
                        Limitation(
                            "The platform writes the identifier with an underscore; "
                            "the colon is restored and no other identifier is "
                            "translated."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "A parent link whose child and parent are both in the "
                        "phenotype namespace is a phenotype classification."
                    ),
                ),
            ),
        ),
    )

    phenotype_id = computed_field(
        parents.shape.disease_id.alter_rows().drop_null().replace("_", ":"),
        definition=FieldDefinition("The child HPO phenotype CURIE."),
        meaning=Omitted,
    )
    parent_id = computed_field(
        parents.shape.parent_id.replace("_", ":"),
        definition=FieldDefinition("The parent HPO phenotype CURIE."),
        meaning=Omitted,
    )

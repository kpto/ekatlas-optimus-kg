"""One row per Open Targets disease the register states in the phenotype namespace."""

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

rows = diseases.where(
    lambda row: row.id.alter_rows().drop_null()
    .before_separator("_")
    .equals("HP")
)


class OpenTargetsDiseasePhenotypeBranch(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="ot_disease_phenotype_branch",
        contract=Contract(
            definition=Definition(
                grain="one row per Open Targets disease in the phenotype namespace",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the phenotype branch of the Open Targets disease register: "
                    "the concepts the platform states under a Human Phenotype "
                    "Ontology identifier.",
                    limitations=(
                        Limitation(
                            "The platform writes the identifier with an underscore; "
                            "the canonical colon is restored and no other identifier "
                            "is translated."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "A disease the platform states under an HP identifier is a "
                        "phenotype concept."
                    ),
                ),
            ),
        ),
    )

    id = computed_field(
        rows.shape.id.alter_rows().drop_null().replace("_", ":"),
        definition=FieldDefinition("The Human Phenotype Ontology CURIE."),
        meaning=Omitted,
    )
    code = computed_field(
        rows.shape.code,
        definition=FieldDefinition("The concept code the platform states."),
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

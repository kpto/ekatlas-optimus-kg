"""One row per disease and phenotype, with the phenotype key normalised."""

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

from project.relation.source.ot_disease_phenotypes import (
    OpenTargetsDiseasePhenotypes,
)

pairs = OpenTargetsDiseasePhenotypes.row_source()

# The platform states phenotype concepts as the disease of some pairs under the
# same columns; this relation is the disease partition, so a pair whose disease is
# a phenotype or process concept is left to the connection that owns its
# namespace.
rows = pairs.where(
    lambda row: row.disease.alter_rows().drop_null()
    .before_separator("_").equals("HP").not_()
    .and_(
        row.disease.alter_rows().drop_null()
        .before_separator("_").equals("GO").not_()
    )
)


class OpenTargetsDiseasePhenotypePairs(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="ot_disease_phenotype_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per disease, phenotype and evidence statement",
                identity=("disease", "phenotype", "evidence"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each pair whose disease is a disease concept with the "
                    "phenotype spelled as its canonical HPO CURIE, so a consumer "
                    "joins it to the disease and phenotype records.",
                    limitations=(
                        Limitation(
                            "The source states the phenotype as `HP_0000119`; the "
                            "underscore is rewritten to the canonical `:` and no "
                            "other identifier is translated."
                        ),
                        Limitation(
                            "The platform states some pairs under a phenotype "
                            "disease key; those belong to the phenotype branch and "
                            "are read by the connection that owns their namespace."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one phenotype the platform states in one "
                          "disease concept."),
                ),
            ),
        ),
    )

    disease = computed_field(
        rows.shape.disease,
        definition=FieldDefinition("The disease identifier."),
        meaning=Omitted,
    )
    phenotype = computed_field(
        rows.shape.phenotype.alter_rows().drop_null().replace("_", ":"),
        definition=FieldDefinition("The HPO phenotype CURIE."),
        meaning=Omitted,
    )
    evidence = computed_field(
        rows.shape.evidence.alter_rows().expand(),
        definition=FieldDefinition("One evidence statement the source gives."),
        meaning=Omitted,
    )

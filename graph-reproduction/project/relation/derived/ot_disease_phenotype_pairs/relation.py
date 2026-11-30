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


class OpenTargetsDiseasePhenotypePairs(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="ot_disease_phenotype_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per disease, phenotype and evidence statement",
                identity=("disease", "phenotype", "evidence"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each disease-phenotype pair with the phenotype spelled "
                    "as its canonical HPO CURIE, so a consumer joins it to the "
                    "phenotype record.",
                    limitations=(
                        Limitation(
                            "The source states the phenotype as `HP_0000119`; the "
                            "underscore is rewritten to the canonical `:` and no "
                            "other identifier is translated."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one phenotype the platform states in one "
                          "disease."),
                ),
            ),
        ),
    )

    disease = computed_field(
        pairs.shape.disease,
        definition=FieldDefinition("The disease identifier."),
        meaning=Omitted,
    )
    phenotype = computed_field(
        pairs.shape.phenotype.alter_rows().drop_null().replace("_", ":"),
        definition=FieldDefinition("The HPO phenotype CURIE."),
        meaning=Omitted,
    )
    evidence = computed_field(
        pairs.shape.evidence.alter_rows().expand(),
        definition=FieldDefinition("One evidence statement the source gives."),
        meaning=Omitted,
    )

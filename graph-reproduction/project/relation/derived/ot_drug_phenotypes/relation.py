"""Each HPO-targeted Open Targets indication as a drug-phenotype row."""

from ekatlas import (
    Array,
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

from project.relation.derived.ot_drug_phenotypes._rows import (
    PhenotypeIndicationRows,
)
from project.relation.source.hp_terms import HpTerms

indications = PhenotypeIndicationRows.row_source()
terms = HpTerms.row_source()

rows = indications.join(
    terms,
    on=lambda indication, term: (indication.phenotype_id, term.id),
    how="inner",
)


class OpenTargetsDrugPhenotypes(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="ot_drug_phenotypes",
        contract=Contract(
            definition=Definition(
                grain="one row per drug and HPO phenotype",
                identity=("drug_id", "phenotype_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each Open Targets indication whose target is an HPO "
                    "phenotype as a drug-phenotype assertion, under the phenotype "
                    "identifier the HPO term uses, for the drug-phenotype "
                    "connection.",
                    limitations=(
                        Limitation(
                            "The platform states the term as a disease target with "
                            "underscore spelling; the translation to the HPO CURIE "
                            "is an identity decision stated here, not a source "
                            "value."
                        ),
                        Limitation(
                            "An indication is a source assertion about a use, not an "
                            "observed adverse reaction, and a term the HPO release "
                            "does not state supplies no row."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one indication of one molecule whose target is "
                        "an HPO phenotype the HPO release also states."
                    ),
                ),
            ),
        ),
    )

    drug_id = computed_field(
        rows.shape.left.extract(lambda indication: indication.drug_id),
        definition=FieldDefinition("The ChEMBL molecule identifier."),
        meaning=Omitted,
    )
    phenotype_id = computed_field(
        rows.shape.left.extract(lambda indication: indication.phenotype_id),
        definition=FieldDefinition("The HPO phenotype identifier."),
        meaning=Omitted,
    )
    reference_ids = computed_field(
        rows.shape.left.extract(lambda indication: indication.reference_ids),
        definition=FieldDefinition(
            "The evidence identifiers the indication's references state."
        ),
        meaning=Omitted,
    )
    max_phase = computed_field(
        rows.shape.left.extract(lambda indication: indication.max_phase),
        definition=FieldDefinition(
            "The highest clinical trial phase the indication states."
        ),
        meaning=Omitted,
    )

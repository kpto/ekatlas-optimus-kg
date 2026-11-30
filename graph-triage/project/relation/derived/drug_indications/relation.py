"""The published drug-indication relation."""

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

from project.relation.derived.drug_indications._rows import IndicationRows


rows = IndicationRows.row_source().distinct()


class DrugIndications(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="drug_indications",
        contract=Contract(
            definition=Definition(
                grain="one row per drug and disease Open Targets asserts",
                identity=("drug_id", "disease_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each drug-disease indication Open Targets asserts as its "
                    "own row.",
                    limitations=(
                        Limitation(
                            "An indication is a source assertion; it is not a "
                            "clinical recommendation."
                        ),
                        Limitation(
                            "The disease identifier is kept in the ontology "
                            "namespace Open Targets states, such as EFO, MONDO or "
                            "HP; the namespaces are not crosswalked."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row asserts that one drug is indicated for one disease."
                    ),
                ),
            ),
        ),
    )

    drug_id = computed_field(
        rows.shape.drug_id,
        definition=FieldDefinition("The ChEMBL identifier of the drug."),
        meaning=Omitted,
    )
    disease_id = computed_field(
        rows.shape.disease_id,
        definition=FieldDefinition("The disease identifier Open Targets states."),
        meaning=Omitted,
    )
    disease_name = computed_field(
        rows.shape.disease_name,
        definition=FieldDefinition("The disease label Open Targets states."),
        meaning=Omitted,
    )

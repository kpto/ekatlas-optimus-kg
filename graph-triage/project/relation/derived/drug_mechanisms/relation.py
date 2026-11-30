"""The published drug-mechanism relation."""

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

from project.modules.collapse_mechanisms import collapse_mechanisms
from project.relation.derived.drug_mechanisms._rows import MechanismRows


pairs = MechanismRows.row_source().custom_op(collapse_mechanisms)


class DrugMechanisms(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="drug_mechanisms",
        contract=Contract(
            definition=Definition(
                grain="one row per drug and gene a mechanism of action pairs",
                identity=("drug_id", "gene_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each drug-gene mechanism of action Open Targets asserts as "
                    "its own row, one representative action type per pair.",
                    limitations=(
                        Limitation(
                            "A mechanism is a mode of action, not an efficacy or "
                            "safety result."
                        ),
                        Limitation(
                            "When Open Targets pairs a drug and gene under several "
                            "action types, the row keeps the smallest by name and "
                            "does not record the others."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row asserts that one drug acts on one gene with one "
                        "action type."
                    ),
                ),
            ),
        ),
    )

    drug_id = computed_field(
        pairs.shape.drug_id,
        definition=FieldDefinition("The ChEMBL identifier of the acting drug."),
        meaning=Omitted,
    )
    gene_id = computed_field(
        pairs.shape.gene_id,
        definition=FieldDefinition("The Ensembl identifier of the acted-on gene."),
        meaning=Omitted,
    )
    relation = computed_field(
        pairs.shape.relation,
        definition=FieldDefinition(
            "The action type Open Targets states for the mechanism."
        ),
        meaning=Omitted,
    )
    relation_assertions = computed_field(
        pairs.shape.relation_assertions,
        definition=FieldDefinition(
            "Every action type Open Targets states for the drug-gene pair."
        ),
        meaning=Omitted,
    )
    relation_conflict = computed_field(
        pairs.shape.relation_conflict,
        definition=FieldDefinition(
            "True when Open Targets states more than one action type."
        ),
        meaning=Omitted,
    )

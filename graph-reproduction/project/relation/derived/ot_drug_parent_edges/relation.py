"""One row per parent molecule and child molecule."""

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

from project.relation.source.ot_drug_molecules import OpenTargetsMolecules

molecules = OpenTargetsMolecules.row_source()


class OpenTargetsDrugParentEdges(DerivedRelation(molecules)):
    options = DerivedRelationOptions(
        name="ot_drug_parent_edges",
        contract=Contract(
            definition=Definition(
                grain="one row per parent and child molecule",
                identity=("parent_id", "child_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the parent-child structure each molecule states as "
                    "parent and child rows, for the drug-drug connection.",
                    limitations=(
                        Limitation(
                            "The parent-child structure groups forms of one "
                            "molecule; it is not a pharmacodynamic interaction."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row names one parent molecule and one child "
                          "molecule."),
                ),
            ),
        ),
    )

    parent_id = computed_field(
        molecules.shape.id,
        definition=FieldDefinition("The parent ChEMBL molecule identifier."),
        meaning=Omitted,
    )
    child_id = computed_field(
        molecules.shape.child_chembl_ids.alter_rows().expand(),
        definition=FieldDefinition("The child ChEMBL molecule identifier."),
        meaning=Omitted,
    )

"""One row per HPO term whose cross-references state a UMLS identifier."""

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

from project.relation.derived.phenotype_identity._xrefs import HpoCrossReferences

xrefs = HpoCrossReferences.row_source()

rows = xrefs.where(
    lambda row: row.xref.before_separator(":").equals("UMLS")
)


class PhenotypeIdentity(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="phenotype_identity",
        contract=Contract(
            definition=Definition(
                grain="one row per HPO term and its UMLS cross-reference",
                identity=("umls_id", "hp_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the phenotype equivalences that join a UMLS-keyed source "
                    "to an HPO-keyed one, for a consumer that must connect a source "
                    "phenotype to the HPO record.",
                    limitations=(
                        Limitation(
                            "It is only as complete and as correct as the release's "
                            "cross-references; a UMLS phenotype the release does not "
                            "cross-reference keeps its native identifier."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "A UMLS cross-reference the HPO states for a term is an "
                        "identity statement: that concept denotes that phenotype."
                    ),
                ),
            ),
        ),
    )

    umls_id = computed_field(
        rows.shape.xref.after_separator(":"),
        definition=FieldDefinition("The UMLS concept identifier the xref states."),
        meaning=Omitted,
    )
    hp_id = computed_field(
        rows.shape.hp_id,
        definition=FieldDefinition("The HPO term identifier."),
        meaning=Omitted,
    )

"""One row per class the disease ontology itself defines."""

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

from project.relation.source.mondo_terms import MondoTerms

terms = MondoTerms.row_source()

rows = terms.where(
    lambda row: row.id.alter_rows().drop_null().before_separator("_").equals("MONDO")
)


class DiseaseOntologyTerms(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="disease_ontology_terms",
        contract=Contract(
            definition=Definition(
                grain="one row per disease class",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the classes the disease ontology itself defines, with "
                    "their labels, definitions and stated cross-references, so a "
                    "consumer names a disease the ontology states and reaches a "
                    "MeSH-keyed source from it.",
                    limitations=(
                        Limitation(
                            "A class imported from another ontology is stated by "
                            "that ontology's identifier and is not a disease class "
                            "here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "A class whose identifier is in the disease ontology's own "
                        "namespace is a disease class."
                    ),
                ),
            ),
        ),
    )

    id = computed_field(
        rows.shape.id,
        definition=FieldDefinition("The disease class identifier."),
        meaning=Omitted,
    )
    name = computed_field(
        rows.shape.name,
        definition=FieldDefinition("The disease label the ontology states."),
        meaning=Omitted,
    )
    description = computed_field(
        rows.shape.definition,
        definition=FieldDefinition("The disease definition the ontology states."),
        meaning=Omitted,
    )
    xrefs = computed_field(
        rows.shape.xrefs,
        definition=FieldDefinition(
            "The cross-references the class states, each a namespace and id."
        ),
        meaning=Omitted,
    )
    deprecated = computed_field(
        rows.shape.deprecated,
        definition=FieldDefinition(
            "Whether the ontology marks the class deprecated."
        ),
        meaning=Omitted,
    )

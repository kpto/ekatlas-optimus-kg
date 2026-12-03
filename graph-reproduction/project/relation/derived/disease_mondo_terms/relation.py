"""One row per exposure-resolved disease and the ontology class it denotes."""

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

from project.relation.derived.ctd_canonical.relation import CtdCanonical
from project.relation.derived.disease_ontology_terms.relation import (
    DiseaseOntologyTerms,
)

terms = DiseaseOntologyTerms.row_source()
resolved = CtdCanonical.row_source()

rows = terms.join(
    resolved,
    on=lambda term, disease: (term.id, disease.disease_id),
    how="inner",
)


class DiseaseMondoTerms(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="disease_mondo_terms",
        contract=Contract(
            definition=Definition(
                grain="one row per disease class and resolved exposure event",
                identity=("disease_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the disease ontology's own label, definition and stated "
                    "cross-references for each disease class the exposure resolution "
                    "places in the graph, so a consumer has the ontology's "
                    "description of a disease no other contributing source names.",
                    limitations=(
                        Limitation(
                            "It is scoped to the classes the exposure resolution "
                            "reaches; a disease class no exposure outcome resolves "
                            "carries its vocabulary only through the register that "
                            "lists it."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row states the label, definition and cross-references "
                        "the disease ontology gives a class the exposure resolution "
                        "placed in the graph."
                    ),
                ),
            ),
        ),
    )

    disease_id = computed_field(
        rows.shape.left.extract(lambda term: term.id),
        definition=FieldDefinition("The canonical disease identifier."),
        meaning=Omitted,
    )
    name = computed_field(
        rows.shape.left.extract(lambda term: term.name),
        definition=FieldDefinition("The disease label the ontology states."),
        meaning=Omitted,
    )
    description = computed_field(
        rows.shape.left.extract(lambda term: term.description),
        definition=FieldDefinition("The disease definition the ontology states."),
        meaning=Omitted,
    )
    xrefs = computed_field(
        rows.shape.left.extract(lambda term: term.xrefs),
        definition=FieldDefinition(
            "The cross-references the class states, each a namespace and id."
        ),
        meaning=Omitted,
    )

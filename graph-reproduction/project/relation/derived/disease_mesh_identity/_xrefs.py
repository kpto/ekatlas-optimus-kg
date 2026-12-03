"""Expand each disease class's cross-references to one row per reference."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.relation.derived.disease_ontology_terms.relation import (
    DiseaseOntologyTerms,
)

terms = DiseaseOntologyTerms.row_source()


class DiseaseMeshCrossReferences(Stage(terms)):
    options = StageOptions(
        name="disease_mesh_cross_references",
        definition=Definition(
            grain="one row per disease class and cross-reference",
            identity=("disease_id", "xref"),
        ),
    )

    disease_id = computed_field(terms.shape.id, meaning=Omitted)
    xref = computed_field(
        terms.shape.xrefs.alter_rows().expand(), meaning=Omitted
    )
    deprecated = computed_field(terms.shape.deprecated, meaning=Omitted)

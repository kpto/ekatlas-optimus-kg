"""One row per Gene Ontology is_a edge, carrying the subject's namespace."""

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

from project.relation.source.go_relations import GoRelations
from project.relation.source.go_terms import GoTerms

is_a = GoRelations.row_source().where(
    lambda relation: relation.pred.alter_rows().drop_null().equals("is_a")
)
joined = is_a.join(
    GoTerms.row_source(),
    on=lambda relation, term: (relation.subject, term.id),
    how="inner",
)


class GoIsAEdges(DerivedRelation(joined)):
    options = DerivedRelationOptions(
        name="go_is_a_edges",
        contract=Contract(
            definition=Definition(
                grain="one row per is_a edge between GO classes",
                identity=("subject", "obj"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each is_a edge with the subject's namespace, so the "
                    "process, component and function hierarchies can each be "
                    "selected without re-deriving the namespace.",
                    limitations=(
                        Limitation(
                            "Only is_a edges between two GO classes are kept; a "
                            "class whose object has no namespace row is dropped."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row names one GO class, one parent and the child's "
                          "namespace."),
                ),
            ),
        ),
    )

    subject = computed_field(
        joined.shape.left.extract(lambda edge: edge.subject),
        definition=FieldDefinition("The child GO class CURIE."),
        meaning=Omitted,
    )
    obj = computed_field(
        joined.shape.left.extract(lambda edge: edge.obj),
        definition=FieldDefinition("The parent GO class CURIE."),
        meaning=Omitted,
    )
    namespace = computed_field(
        joined.shape.right.extract(lambda term: term.namespace),
        definition=FieldDefinition("The child class's namespace."),
        meaning=Omitted,
    )

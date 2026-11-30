"""One row per Open Targets target and GO annotation."""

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

from project.relation.source.ot_targets import OpenTargetsTargets

targets = OpenTargetsTargets.row_source()


class OpenTargetsGeneGoAnnotations(DerivedRelation(targets)):
    options = DerivedRelationOptions(
        name="ot_gene_go_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per target and GO annotation",
                identity=("id", "go"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the Gene Ontology annotations each Ensembl target "
                    "states as their own rows, so the process, component and "
                    "function connections share one source.",
                    limitations=(
                        Limitation(
                            "An annotation is the platform's assertion of a term "
                            "for a gene product, not a measured activity."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one GO annotation of one target."),
                ),
            ),
        ),
    )

    id = computed_field(
        targets.shape.id,
        definition=FieldDefinition("The Ensembl target identifier."),
        meaning=Omitted,
    )
    go = computed_field(
        targets.shape.go.alter_rows().expand(),
        definition=FieldDefinition("One GO annotation the target states."),
        meaning=Omitted,
    )

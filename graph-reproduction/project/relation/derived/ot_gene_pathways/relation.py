"""One row per Open Targets target and Reactome pathway."""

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


class OpenTargetsGenePathways(DerivedRelation(targets)):
    options = DerivedRelationOptions(
        name="ot_gene_pathways",
        contract=Contract(
            definition=Definition(
                grain="one row per target and pathway",
                identity=("id", "pathways"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the pathway memberships each Ensembl target states as "
                    "their own rows, for the pathway-gene connection.",
                    limitations=(
                        Limitation(
                            "A membership is a curated grouping the platform "
                            "states, not a physical complex."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one pathway membership of one target."),
                ),
            ),
        ),
    )

    id = computed_field(
        targets.shape.id,
        definition=FieldDefinition("The Ensembl target identifier."),
        meaning=Omitted,
    )
    pathways = computed_field(
        targets.shape.pathways.alter_rows().expand(),
        definition=FieldDefinition("One Reactome pathway the target states."),
        meaning=Omitted,
    )

"""Open Targets targets: the Ensembl gene register."""

from ekatlas import (
    Array,
    Claim,
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    Struct,
    field,
)

from project.asset.opentargets import OpenTargets


class GoAnnotation(Struct):
    id: Field[str] = field(
        definition=FieldDefinition("The GO CURIE of the annotation."),
        meaning=Omitted,
    )
    aspect: Field[str] = field(
        definition=FieldDefinition(
            "The GO aspect code: P process, C component, F function."
        ),
        meaning=Omitted,
    )
    evidence: Field[str] = field(
        definition=FieldDefinition("The GO evidence code stated."),
        meaning=Omitted,
    )
    gene_product: Field[str] = field(
        name="geneProduct",
        definition=FieldDefinition("The gene product the annotation names."),
        meaning=Omitted,
    )
    eco_id: Field[str] = field(
        name="ecoId",
        definition=FieldDefinition("The Evidence and Conclusion Ontology id."),
        meaning=Omitted,
    )


class PathwayAnnotation(Struct):
    pathway_id: Field[str] = field(
        name="pathwayId",
        definition=FieldDefinition("The Reactome stable identifier."),
        meaning=Omitted,
    )
    pathway: Field[str] = field(
        definition=FieldDefinition("The pathway name stated."),
        meaning=Omitted,
    )
    top_level_term: Field[str] = field(
        name="topLevelTerm",
        definition=FieldDefinition("The top-level Reactome category stated."),
        meaning=Omitted,
    )


class OpenTargetsTargets(SourceRelation[OpenTargets]):
    options = SourceRelationOptions(
        name="ot_targets",
        contract=Contract(
            definition=Definition(
                grain="one row per Open Targets target",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the Ensembl-keyed gene register the disease-gene "
                    "connection reads.",
                    limitations=(
                        Limitation(
                            "It carries only targets Open Targets lists; other genes "
                            "are absent."
                        ),
                    ),
                ),
                claims=(
                    Claim("The identifier is an Ensembl gene id."),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=FieldDefinition("The Ensembl gene identifier."),
        meaning=Omitted,
    )
    symbol: Field[str] = field(
        name="approvedSymbol",
        definition=FieldDefinition("The approved gene symbol."),
        meaning=Omitted,
    )
    approved_name: Field[str] = field(
        name="approvedName",
        definition=FieldDefinition("The approved gene name."),
        meaning=Omitted,
    )
    go: Field[Array[GoAnnotation]] = field(
        definition=FieldDefinition(
            "The GO annotations the platform lists for the target."
        ),
        meaning=Omitted,
    )
    pathways: Field[Array[PathwayAnnotation]] = field(
        definition=FieldDefinition(
            "The Reactome pathways the platform lists for the target."
        ),
        meaning=Omitted,
    )

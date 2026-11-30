"""The DisGeNET curated gene-disease source relation."""

from ekatlas import (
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
    field,
)

from project.asset.disgenet import Disgenet


class DisgenetAssociations(SourceRelation[Disgenet]):
    options = SourceRelationOptions(
        name="disgenet_associations",
        contract=Contract(
            definition=Definition(
                grain="one row per curated gene-disease association",
                identity=("geneId", "diseaseId"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the curated gene-disease rows the triage reads as "
                    "supporting evidence.",
                    limitations=(
                        Limitation(
                            "The score is DisGeNET's own and is not a probability."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row asserts one association between one gene and one "
                        "disease or phenotype."
                    ),
                ),
            ),
        ),
    )

    gene_id: Field[str] = field(
        name="geneId",
        definition=FieldDefinition("The NCBI gene identifier DisGeNET states."),
        meaning=Omitted,
    )
    gene_symbol: Field[str] = field(
        name="geneSymbol",
        definition=FieldDefinition("The gene symbol DisGeNET states."),
        meaning=Omitted,
    )
    disease_id: Field[str] = field(
        name="diseaseId",
        definition=FieldDefinition("The UMLS disease identifier DisGeNET states."),
        meaning=Omitted,
    )
    disease_name: Field[str] = field(
        name="diseaseName",
        definition=FieldDefinition("The disease name DisGeNET states."),
        meaning=Omitted,
    )
    disease_type: Field[str] = field(
        name="diseaseType",
        definition=FieldDefinition(
            "The DisGeNET class of the second term, such as disease or phenotype."
        ),
        meaning=Omitted,
    )
    score: Field[str] = field(
        name="score",
        definition=FieldDefinition("The DisGeNET association score."),
        meaning=Omitted,
    )

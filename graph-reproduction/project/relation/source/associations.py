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
                    "Supply the curated gene-disease rows the disease-gene "
                    "connection reads.",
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
        definition=FieldDefinition("Whether the row is a disease or a phenotype."),
        meaning=Omitted,
    )
    score: Field[str] = field(
        name="score",
        definition=FieldDefinition("The DisGeNET association score."),
        meaning=Omitted,
    )
    dsi: Field[str] = field(
        name="DSI",
        definition=FieldDefinition("The disease specificity index."),
        meaning=Omitted,
    )
    dpi: Field[str] = field(
        name="DPI",
        definition=FieldDefinition("The disease pleiotropy index."),
        meaning=Omitted,
    )
    ei: Field[str] = field(
        name="EI",
        definition=FieldDefinition("The evidence index."),
        meaning=Omitted,
    )
    year_initial: Field[str] = field(
        name="YearInitial",
        definition=FieldDefinition("The first year the association was reported."),
        meaning=Omitted,
    )
    year_final: Field[str] = field(
        name="YearFinal",
        definition=FieldDefinition("The last year the association was reported."),
        meaning=Omitted,
    )
    nof_pmids: Field[str] = field(
        name="NofPmids",
        definition=FieldDefinition("The number of supporting PubMed records."),
        meaning=Omitted,
    )
    nof_snps: Field[str] = field(
        name="NofSnps",
        definition=FieldDefinition("The number of supporting SNPs."),
        meaning=Omitted,
    )

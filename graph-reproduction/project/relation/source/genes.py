"""The HGNC approved-gene source relation: the gene identity backbone."""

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

from project.asset.hgnc import HgNc


class GeneNames(SourceRelation[HgNc]):
    options = SourceRelationOptions(
        name="gene_names",
        contract=Contract(
            definition=Definition(
                grain="one row per approved gene",
                identity=("NCBI Gene ID",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the approved-gene rows the gene identity crosswalk reads.",
                    limitations=(
                        Limitation(
                            "A row whose cross-references are blank supplies that "
                            "identifier as absent, not as a default."
                        ),
                    ),
                ),
                claims=(
                    Claim("The register holds one approved gene per row."),
                ),
            ),
        ),
    )

    symbol: Field[str] = field(
        name="Approved symbol",
        definition=FieldDefinition("The HGNC approved symbol."),
        meaning=Omitted,
    )
    ncbi_gene_id: Field[str] = field(
        name="NCBI Gene ID",
        definition=FieldDefinition("The NCBI gene identifier."),
        meaning=Omitted,
    )
    uniprot_id: Field[str] = field(
        name="UniProt ID(supplied by UniProt)",
        definition=FieldDefinition("The UniProt accession, where stated."),
        meaning=Omitted,
    )

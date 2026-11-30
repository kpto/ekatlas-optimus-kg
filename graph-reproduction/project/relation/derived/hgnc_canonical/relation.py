"""Each approved gene under the identifier the canonical gene space keys it by."""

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

from project.relation.derived.gene_identity.relation import GeneIdentity
from project.relation.derived.hgnc_canonical._rows import HgNcGenes

hgnc = HgNcGenes.row_source()
identity = GeneIdentity.row_source()

rows = hgnc.join(
    identity,
    on=lambda h, i: (h.ncbi_id, i.ncbi_id),
    how="left",
)


class HgNcCanonical(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="hgnc_canonical",
        contract=Contract(
            definition=Definition(
                grain="one row per approved gene and resolved identifier",
                identity=("gene_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each approved gene under the identifier the graph's gene "
                    "identity space keys it by, so the gene record and every "
                    "connection that names it meet in one node.",
                    limitations=(
                        Limitation(
                            "A gene the crosswalk does not resolve keeps its NCBI "
                            "identifier and so does not join the Ensembl-keyed "
                            "genes."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "A row is one approved gene, keyed by its Ensembl identifier "
                        "where the crosswalk resolves one and by its NCBI identifier "
                        "otherwise."
                    ),
                ),
            ),
        ),
    )

    gene_id = computed_field(
        rows.shape.right.extract(lambda i: i.ensembl_id).default_to(
            rows.shape.left.extract(lambda h: h.ncbi_id)
        ),
        definition=FieldDefinition("The canonical gene identifier."),
        meaning=Omitted,
    )
    name = computed_field(
        rows.shape.left.extract(lambda h: h.symbol),
        definition=FieldDefinition("The HGNC approved symbol."),
        meaning=Omitted,
    )

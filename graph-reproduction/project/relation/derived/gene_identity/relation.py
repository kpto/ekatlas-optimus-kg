"""One row per gene whose HGNC symbol and Open Targets symbol agree."""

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

from project.relation.derived.gene_identity._rows import HgNcSymbols
from project.relation.source.ot_targets import OpenTargetsTargets

hgnc = HgNcSymbols.row_source()
targets = OpenTargetsTargets.row_source()

rows = hgnc.join(
    targets,
    on=lambda h, t: (h.symbol, t.symbol),
    how="inner",
).distinct()


class GeneIdentity(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="gene_identity",
        contract=Contract(
            definition=Definition(
                grain="one row per agreeing symbol pair",
                identity=("ncbi_id", "ensembl_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the gene equivalences the gene record and its connections "
                    "merge on, for a consumer that must join an NCBI-keyed source to "
                    "an Ensembl-keyed one.",
                    limitations=(
                        Limitation(
                            "Symbol equality is the only evidence; it may merge "
                            "distinct loci or drop genes whose symbol changed."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "An HGNC approved symbol and an Open Targets approvedSymbol "
                        "that agree denote one gene."
                    ),
                ),
            ),
        ),
    )

    ncbi_id = computed_field(
        rows.shape.left.extract(lambda h: h.ncbi_id),
        definition=FieldDefinition("The NCBI gene identifier HGNC states."),
        meaning=Omitted,
    )
    ensembl_id = computed_field(
        rows.shape.right.extract(lambda t: t.id),
        definition=FieldDefinition("The Ensembl gene identifier Open Targets states."),
        meaning=Omitted,
    )

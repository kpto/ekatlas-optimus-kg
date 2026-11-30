"""The approved-gene register with its columns under declared field names."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.expression.trim_text import trim_text
from project.relation.source.genes import GeneNames

genes = GeneNames.row_source()


class HgNcSymbols(Stage(genes)):
    options = StageOptions(
        name="hgnc_symbols",
        definition=Definition(
            grain="one row per approved gene with an NCBI identifier",
            identity=("ncbi_id",),
        ),
    )

    ncbi_id = computed_field(
        trim_text(genes.shape.ncbi_gene_id.alter_rows().drop_null()),
        name="ncbi_id",
        meaning=Omitted,
    )
    symbol = computed_field(genes.shape.symbol, name="symbol", meaning=Omitted)

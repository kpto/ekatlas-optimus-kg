"""One row per exposure-protein link with its gene in the canonical space."""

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

from project.expression.trim_text import trim_text
from project.relation.derived.gene_identity.relation import GeneIdentity
from project.relation.source.prime_kg_edges import PrimeKgEdges

edges = PrimeKgEdges.row_source().where(
    lambda row: row.relation.alter_rows().drop_null().equals("exposure_protein")
).where(
    lambda row: row.x_type.alter_rows().drop_null().equals("exposure")
)
genes = GeneIdentity.row_source()

rows = edges.join(
    genes,
    on=lambda e, g: (
        trim_text(e.y_id.alter_rows().drop_null()),
        g.ncbi_id,
    ),
    how="left",
)


class PrimeKgExposureGene(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="prime_kg_exposure_gene",
        contract=Contract(
            definition=Definition(
                grain="one row per exposure link and resolved gene",
                identity=("exposure_id", "gene_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each PrimeKG exposure-protein link with its gene expressed "
                    "in the graph's canonical identity space, so it meets a "
                    "DisGeNET or Open Targets gene on the same node.",
                    limitations=(
                        Limitation(
                            "A gene the crosswalk does not cover keeps its Entrez "
                            "identifier and so does not join the Ensembl-keyed genes."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one PrimeKG exposure-protein link whose gene is "
                        "keyed canonically where the crosswalk resolves it."
                    ),
                ),
            ),
        ),
    )

    exposure_id = computed_field(
        rows.shape.left.extract(lambda e: e.x_id),
        definition=FieldDefinition("The MeSH exposure identifier."),
        meaning=Omitted,
    )
    gene_id = computed_field(
        rows.shape.right.extract(lambda g: g.ensembl_id).default_to(
            trim_text(
                rows.shape.left.extract(lambda e: e.y_id)
                .alter_rows()
                .drop_null()
            )
        ),
        definition=FieldDefinition("The canonical gene identifier."),
        meaning=Omitted,
    )
    gene_name = computed_field(
        rows.shape.left.extract(lambda e: e.y_name),
        definition=FieldDefinition("The gene name PrimeKG states."),
        meaning=Omitted,
    )

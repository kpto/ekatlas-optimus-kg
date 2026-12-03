"""Each curated gene-disease association with both endpoints in the canonical space."""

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

from project.relation.derived.disease_identity.relation import DiseaseIdentity
from project.relation.derived.disgenet_canonical._rows import GeneResolvedAssociations

resolved = GeneResolvedAssociations.row_source()
# The disease crosswalk is the disease partition; the platform states phenotype,
# process and anatomy concepts in the same register under their own namespaces, so
# those are excluded here and a source disease that would meet one keeps its native
# identifier instead.
diseases = DiseaseIdentity.row_source().where(
    lambda d: d.disease_id.alter_rows().drop_null()
    .before_separator("_").equals("HP").not_()
    .and_(
        d.disease_id.alter_rows().drop_null()
        .before_separator("_").equals("GO").not_()
    )
    .and_(
        d.disease_id.alter_rows().drop_null()
        .before_separator("_").equals("UBERON").not_()
    )
)

rows = resolved.join(
    diseases,
    on=lambda r, d: (r.disease_id, d.umls_id),
    how="left",
)


class DisgenetCanonical(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="disgenet_canonical",
        contract=Contract(
            definition=Definition(
                grain="one row per curated association and resolved identifier",
                identity=("disease_id", "gene_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each curated gene-disease association with both endpoints "
                    "expressed in the graph's canonical identity space, so a source "
                    "edge meets the Open Targets edge on the same nodes.",
                    limitations=(
                        Limitation(
                            "An endpoint the crosswalk does not cover keeps its "
                            "DisGeNET identifier and so does not join the canonical "
                            "node of that entity."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one curated association whose disease and gene "
                        "are keyed canonically where the crosswalks resolve them."
                    ),
                ),
            ),
        ),
    )

    disease_id = computed_field(
        rows.shape.right.extract(lambda d: d.disease_id).default_to(
            rows.shape.left.extract(lambda r: r.disease_id).alter_rows().drop_null()
        ),
        definition=FieldDefinition("The canonical disease identifier."),
        meaning=Omitted,
    )
    source_disease_id = computed_field(
        rows.shape.left.extract(lambda r: r.disease_id),
        definition=FieldDefinition("The DisGeNET disease identifier the row states."),
        meaning=Omitted,
    )
    gene_id = computed_field(
        rows.shape.left.extract(lambda r: r.gene_id),
        definition=FieldDefinition("The canonical gene identifier."),
        meaning=Omitted,
    )
    disease_name = computed_field(
        rows.shape.left.extract(lambda r: r.disease_name),
        definition=FieldDefinition("The disease name DisGeNET states."),
        meaning=Omitted,
    )
    gene_symbol = computed_field(
        rows.shape.left.extract(lambda r: r.gene_symbol),
        definition=FieldDefinition("The gene symbol DisGeNET states."),
        meaning=Omitted,
    )
    disease_type = computed_field(
        rows.shape.left.extract(lambda r: r.disease_type),
        definition=FieldDefinition("Whether the row is a disease or a phenotype."),
        meaning=Omitted,
    )
    score = computed_field(
        rows.shape.left.extract(lambda r: r.score),
        definition=FieldDefinition("The DisGeNET association score."),
        meaning=Omitted,
    )
    dsi = computed_field(
        rows.shape.left.extract(lambda r: r.dsi),
        definition=FieldDefinition("The DisGeNET evidence field dsi."),
        meaning=Omitted,
    )
    dpi = computed_field(
        rows.shape.left.extract(lambda r: r.dpi),
        definition=FieldDefinition("The DisGeNET evidence field dpi."),
        meaning=Omitted,
    )
    ei = computed_field(
        rows.shape.left.extract(lambda r: r.ei),
        definition=FieldDefinition("The DisGeNET evidence field ei."),
        meaning=Omitted,
    )
    year_initial = computed_field(
        rows.shape.left.extract(lambda r: r.year_initial),
        definition=FieldDefinition("The DisGeNET evidence field year_initial."),
        meaning=Omitted,
    )
    year_final = computed_field(
        rows.shape.left.extract(lambda r: r.year_final),
        definition=FieldDefinition("The DisGeNET evidence field year_final."),
        meaning=Omitted,
    )
    nof_pmids = computed_field(
        rows.shape.left.extract(lambda r: r.nof_pmids),
        definition=FieldDefinition("The DisGeNET evidence field nof_pmids."),
        meaning=Omitted,
    )
    nof_snps = computed_field(
        rows.shape.left.extract(lambda r: r.nof_snps),
        definition=FieldDefinition("The DisGeNET evidence field nof_snps."),
        meaning=Omitted,
    )

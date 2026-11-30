"""Each DisGeNET phenotype row with its phenotype in the canonical HPO space."""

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

from project.relation.derived.disgenet_canonical.relation import DisgenetCanonical
from project.relation.derived.phenotype_identity.relation import PhenotypeIdentity

canonical = DisgenetCanonical.row_source().where(
    lambda row: row.disease_type.alter_rows().drop_null().equals("phenotype")
)
identity = PhenotypeIdentity.row_source()

rows = canonical.join(
    identity,
    on=lambda c, p: (c.source_disease_id, p.umls_id),
    how="left",
)


class DisgenetPhenotypeCanonical(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="disgenet_phenotype_canonical",
        contract=Contract(
            definition=Definition(
                grain="one row per phenotype association and resolved phenotype",
                identity=("disease_id", "gene_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each curated gene-phenotype association with its phenotype "
                    "expressed as the HPO identifier the crosswalk resolves it to, so "
                    "a source phenotype meets the HPO record on the same node.",
                    limitations=(
                        Limitation(
                            "A phenotype the HPO crosswalk does not cover keeps its "
                            "UMLS identifier and so does not join the HPO-keyed "
                            "phenotypes."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one curated association the file types as a "
                        "phenotype, keyed by HPO where the crosswalk resolves it."
                    ),
                ),
            ),
        ),
    )

    disease_id = computed_field(
        rows.shape.right.extract(lambda p: p.hp_id).default_to(
            rows.shape.left.extract(lambda c: c.source_disease_id)
            .alter_rows()
            .drop_null()
        ),
        definition=FieldDefinition("The canonical phenotype identifier."),
        meaning=Omitted,
    )
    gene_id = computed_field(
        rows.shape.left.extract(lambda c: c.gene_id),
        definition=FieldDefinition("The canonical gene identifier."),
        meaning=Omitted,
    )
    disease_name = computed_field(
        rows.shape.left.extract(lambda c: c.disease_name),
        definition=FieldDefinition("The phenotype name DisGeNET states."),
        meaning=Omitted,
    )
    score = computed_field(
        rows.shape.left.extract(lambda c: c.score),
        definition=FieldDefinition("The DisGeNET evidence field score."),
        meaning=Omitted,
    )
    dsi = computed_field(
        rows.shape.left.extract(lambda c: c.dsi),
        definition=FieldDefinition("The DisGeNET evidence field dsi."),
        meaning=Omitted,
    )
    dpi = computed_field(
        rows.shape.left.extract(lambda c: c.dpi),
        definition=FieldDefinition("The DisGeNET evidence field dpi."),
        meaning=Omitted,
    )
    ei = computed_field(
        rows.shape.left.extract(lambda c: c.ei),
        definition=FieldDefinition("The DisGeNET evidence field ei."),
        meaning=Omitted,
    )
    year_initial = computed_field(
        rows.shape.left.extract(lambda c: c.year_initial),
        definition=FieldDefinition("The DisGeNET evidence field year_initial."),
        meaning=Omitted,
    )
    year_final = computed_field(
        rows.shape.left.extract(lambda c: c.year_final),
        definition=FieldDefinition("The DisGeNET evidence field year_final."),
        meaning=Omitted,
    )
    nof_pmids = computed_field(
        rows.shape.left.extract(lambda c: c.nof_pmids),
        definition=FieldDefinition("The DisGeNET evidence field nof_pmids."),
        meaning=Omitted,
    )
    nof_snps = computed_field(
        rows.shape.left.extract(lambda c: c.nof_snps),
        definition=FieldDefinition("The DisGeNET evidence field nof_snps."),
        meaning=Omitted,
    )

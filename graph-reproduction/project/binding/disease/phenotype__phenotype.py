"""Bind the Open Targets disease-phenotype pairs to the disease-phenotype edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.disease.phenotype__phenotype import DiseasePhenotypeEdge
from project.relation.derived.ot_disease_phenotype_pairs.relation import (
    OpenTargetsDiseasePhenotypePairs,
)


disease_phenotype_binding = edge_binding(
    target=DiseasePhenotypeEdge,
    rows=OpenTargetsDiseasePhenotypePairs.row_source(),
    bind=lambda row: EdgeValues(
        build_key=row.disease.alter_rows().drop_null().append("::DIS-PHE::").append(
            row.phenotype
        ),
        source_build_key=row.disease.alter_rows().drop_null(),
        target_build_key=row.phenotype,
        properties=DiseasePhenotypeEdge(
            aspect=row.evidence.extract(lambda e: e.aspect),
            bio_curation=row.evidence.extract(lambda e: e.bio_curation),
            evidence_type=row.evidence.extract(lambda e: e.evidence_type),
            frequency=row.evidence.extract(lambda e: e.frequency),
            modifiers=row.evidence.extract(lambda e: e.modifiers),
            onset=row.evidence.extract(lambda e: e.onset),
            qualifier_not=row.evidence.extract(lambda e: e.qualifier_not),
            references=row.evidence.extract(lambda e: e.references),
            sexes=row.evidence.extract(lambda e: e.sexes),
            relation=value_expression("PHENOTYPE_PRESENT"),
            sources=value_expression(["open_targets"]),
            relation_assertions=value_expression(["open_targets:PHENOTYPE_PRESENT"]),
            relation_conflict=value_expression(False),
            undirected=value_expression(True),
        ),
    ),
    name="opentargets_disease_phenotype",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_disease_phenotype_pairs relation fulfils the DIS-PHE use as "
                "the cross-domain link a consumer follows from a disease to a "
                "phenotype: each ot_disease_phenotype_pairs row supplies one "
                "disease-to-phenotype edge keyed by the disease and HPO "
                "identifiers, covering every pair the platform states as present "
                "whose disease is a disease concept.",
                limitations=(
                    Limitation(
                        "The qualifier, frequency and onset of the assertion are "
                        "not written to the edge, and an explicitly absent "
                        "phenotype is not published here."
                    ),
                ),
            ),
            claims=(Claim("One Open Targets disease-phenotype row produces one edge."),),
        ),
    ),
)

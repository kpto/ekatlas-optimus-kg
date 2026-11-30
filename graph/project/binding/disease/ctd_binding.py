"""Bind the CTD disease outcomes to the disease record."""

from ekatlas import (
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from project.graph.disease.node import DiseaseNode
from project.relation.source.ctd_exposure_events import CtdExposureEvents


ctd_disease_binding = node_binding(
    target=DiseaseNode,
    rows=CtdExposureEvents.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.disease_id.alter_rows().drop_null(),
        properties=DiseaseNode(name=row.disease_name),
    ),
    name="ctd_disease",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ctd_exposure_events relation fulfils the disease record use as "
                "the clinical outcome a consumer traverses to: each "
                "ctd_exposure_events row that states a disease supplies one disease "
                "node keyed by its MeSH identifier, covering every outcome the file "
                "names, and a row with no stated disease supplies no node.",
                limitations=(
                    Limitation(
                        "The key is a MeSH descriptor, a different space from the "
                        "UMLS and ontology identifiers the other disease bindings "
                        "use; this record exists so an exposure-disease edge "
                        "resolves."
                    ),
                ),
            ),
            claims=(Claim("One CTD event row with a disease produces one disease node."),),
        ),
    ),
)

"""Bind the Open Targets targets to the gene record."""

from typing import cast

from ekatlas import (
    Array,
    Selection,
    value_expression,
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    Purpose,
    node_binding,
)

from ekatlas.kernel import ArrayType, INT, NullableType, STR

from project.graph.gene.node import GeneNode
from project.relation.source.ot_targets import (
    CancerHallmark,
    ChemicalProbe,
    HallmarkAttribute,
    Homologue,
    LabelSource,
    OpenTargetsTargets,
    ProteinId,
    SafetyLiability,
    SubcellularLocation,
    TargetClass,
    TargetConstraint,
    TargetXref,
    Tractability,
)


opentargets_gene_binding = node_binding(
    target=GeneNode,
    rows=OpenTargetsTargets.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.id.alter_rows().drop_null(),
        properties=GeneNode(
            genomic_location=row.genomic_location.extract(lambda g: g.chromosome),
            canonical_transcript=row.canonical_transcript.extract(lambda t: t.id),
            synonyms=cast("Selection[Array[LabelSource]]", row.synonyms).transform_items(lambda item: item.extract(lambda s: s.label)).drop_null_items(),
            symbol_synonyms=cast("Selection[Array[LabelSource]]", row.symbol_synonyms).transform_items(lambda item: item.extract(lambda s: s.label)).drop_null_items(),
            name_synonyms=cast("Selection[Array[LabelSource]]", row.name_synonyms).transform_items(lambda item: item.extract(lambda s: s.label)).drop_null_items(),
            subcellular_locations=cast("Selection[Array[SubcellularLocation]]", row.subcellular_locations).transform_items(lambda item: item.extract(lambda s: s.location)).drop_null_items(),
            target_class=cast("Selection[Array[TargetClass]]", row.target_class).transform_items(lambda item: item.extract(lambda t: t.label)).drop_null_items(),
            chemical_probes=cast("Selection[Array[ChemicalProbe]]", row.chemical_probes).transform_items(lambda item: item.extract(lambda c: c.id)).drop_null_items(),
            homologues=cast("Selection[Array[Homologue]]", row.homologues).transform_items(lambda item: item.extract(lambda h: h.target_gene_symbol)).drop_null_items(),
            tractability=cast("Selection[Array[Tractability]]", row.tractability).transform_items(lambda item: item.extract(lambda t: t.modality)).drop_null_items(),
            safety_liabilities=cast("Selection[Array[SafetyLiability]]", row.safety_liabilities).transform_items(lambda item: item.extract(lambda s: s.event)).drop_null_items(),
            constraint_scores=cast("Selection[Array[TargetConstraint]]", row.constraints).transform_items(lambda item: item.extract(lambda c: c.constraint_type)).drop_null_items(),
            target_enabling_package=row.tep.extract(lambda t: t.description),
            associated_proteins=cast("Selection[Array[ProteinId]]", row.protein_ids).transform_items(lambda item: item.extract(lambda p: p.id)).drop_null_items(),
            obsolete_symbols=cast("Selection[Array[LabelSource]]", row.obsolete_symbols).transform_items(lambda item: item.extract(lambda s: s.label)).drop_null_items(),
            obsolete_names=cast("Selection[Array[LabelSource]]", row.obsolete_names).transform_items(lambda item: item.extract(lambda s: s.label)).drop_null_items(),
            xrefs=cast("Selection[Array[TargetXref]]", row.db_xrefs).transform_items(lambda item: item.extract(lambda x: x.id)).drop_null_items(),
            hallmarks_attributes=cast("Selection[Array[HallmarkAttribute]]", row.hallmarks.extract(lambda h: h.attributes)).transform_items(lambda item: item.extract(lambda a: a.description)).drop_null_items(),
            cancer_hallmarks=cast("Selection[Array[CancerHallmark]]", row.hallmarks.extract(lambda h: h.cancer_hallmarks)).transform_items(lambda item: item.extract(lambda c: c.label)).drop_null_items(),
            symbol=row.symbol,
            biotype=row.biotype,
            transcript_ids=row.transcript_ids,
            alternative_genes=row.alternative_genes,
            function_descriptions=row.function_descriptions,
            canonical_exons=row.canonical_exons,
            transcription_start_site=row.tss,
            sources=value_expression(["open_targets"]),
name=row.symbol),
    ),
    name="opentargets_gene",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ot_targets relation fulfils the gene record use as the Ensembl-keyed "
                "molecular endpoint of a disease connection: each ot_targets row "
                "supplies one gene node keyed by its Ensembl identifier, covering "
                "every target Open Targets lists, and a row with a blank identifier "
                "supplies no node.",
                limitations=(
                    Limitation(
                        "A target whose approved symbol does not agree with the "
                        "register's symbol is not crosswalked; only the crosswalk's "
                        "declared equivalences join it to the record."
                    ),
                ),
            ),
            claims=(Claim("One Open Targets target row produces one gene node."),),
        ),
    ),
)

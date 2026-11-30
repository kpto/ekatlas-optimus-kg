"""Bind the PrimeKG exposure-protein targets to the gene record."""

from ekatlas import (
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
from project.relation.derived.prime_kg_exposure_gene.relation import (
    PrimeKgExposureGene,
)


prime_kg_exposure_gene_binding = node_binding(
    target=GeneNode,
    rows=PrimeKgExposureGene.row_source(),
    bind=lambda row: NodeValues(
        build_key=row.gene_id,
        properties=GeneNode(
            genomic_location=value_expression(None, logical_type=NullableType(STR)),
            canonical_transcript=value_expression(None, logical_type=NullableType(STR)),
            synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            symbol_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            name_synonyms=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            subcellular_locations=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            target_class=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            chemical_probes=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            homologues=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            tractability=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            safety_liabilities=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            constraint_scores=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            target_enabling_package=value_expression(None, logical_type=NullableType(STR)),
            associated_proteins=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            obsolete_symbols=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            obsolete_names=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            xrefs=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            hallmarks_attributes=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            cancer_hallmarks=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            symbol=value_expression(None, logical_type=NullableType(STR)),
            biotype=value_expression(None, logical_type=NullableType(STR)),
            transcript_ids=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            alternative_genes=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            function_descriptions=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            canonical_exons=value_expression(None, logical_type=NullableType(ArrayType(STR))),
            transcription_start_site=value_expression(None, logical_type=NullableType(INT)),
            sources=value_expression(["prime_kg"]),
name=row.gene_name),
    ),
    name="prime_kg_exposure_gene_node",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The prime_kg_exposure_gene relation fulfils the gene record use as "
                "the molecular endpoint of an exposure connection: each "
                "prime_kg_exposure_gene row supplies one gene node keyed by the "
                "canonical identifier the gene crosswalk resolves it to, covering "
                "every gene the file names.",
                limitations=(
                    Limitation(
                        "This binding exists so an exposure-gene edge resolves; an "
                        "endpoint the crosswalk does not resolve keeps its Entrez "
                        "identifier."
                    ),
                ),
            ),
            claims=(Claim("One PrimeKG exposure-protein row produces one gene node."),),
        ),
    ),
)

"""gene record."""

from ekatlas import (
    Array,
    Claim,
    Limitation,
    Meaning,
    Node,
    NodeOptions,
    PropertySlot,
    Purpose,
    property,
)


class GeneNode(Node):

    options = NodeOptions(
        name="gene",
        meaning=Meaning(
            purpose=Purpose(
                "Use a gene record as the molecular entity a consumer traverses to when following disease, drug or pathway connections.",
                limitations=(Limitation("Genes reached only through an NCBI identifier that could not be crosswalked to Ensembl remain under that identifier."),),
            ),
            claims=(Claim("A gene record is identified by an Ensembl gene identifier, with NCBI and UniProt cross-references where the sources provide them."),),
        ),
    )

    name: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The gene symbol as the contributing source writes it."),)),
    )

    sources: PropertySlot[Array[str]] = property(
        meaning=Meaning(
            claims=(Claim("The datasets that contributed the record."),),
        ),
    )
    symbol: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The approved symbol the source states."),)),
    )
    biotype: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The gene biotype the source states."),)),
    )
    transcript_ids: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The transcript identifiers the source states."),)),
    )
    alternative_genes: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The alternative gene identifiers the source states."),)),
    )
    function_descriptions: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The function descriptions the source states."),)),
    )
    canonical_exons: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The canonical exon identifiers the source states."),)),
    )
    transcription_start_site: PropertySlot[int | None] = property(
        meaning=Meaning(claims=(Claim("The transcription start site the source states."),)),
    )
    genomic_location: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The genomic location the source states."),)),
    )
    canonical_transcript: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The canonical transcript identifier the source states."),)),
    )
    synonyms: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The synonyms the source states."),)),
    )
    symbol_synonyms: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The symbol synonyms the source states."),)),
    )
    name_synonyms: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The name synonyms the source states."),)),
    )
    subcellular_locations: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The subcellular locations the source states."),)),
    )
    target_class: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The target classes the source states."),)),
    )
    chemical_probes: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The chemical probes the source states."),)),
    )
    homologues: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The homologues the source states."),)),
    )
    tractability: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The tractability modalities the source states."),)),
    )
    safety_liabilities: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The safety liabilities the source states."),)),
    )
    constraint_scores: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The constraint scores the source states."),)),
    )
    target_enabling_package: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The target-enabling package the source states."),)),
    )
    associated_proteins: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The associated protein identifiers the source states."),)),
    )
    obsolete_symbols: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The obsolete symbols the source states."),)),
    )
    obsolete_names: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The obsolete names the source states."),)),
    )
    xrefs: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The cross-references the source states."),)),
    )
    hallmarks_attributes: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The hallmark attributes the source states."),)),
    )
    cancer_hallmarks: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The cancer hallmarks the source states."),)),
    )

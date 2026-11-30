"""Open Targets targets: the Ensembl gene register."""

from ekatlas import (
    Array,
    Claim,
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    Struct,
    field,
)

from project.asset.opentargets import OpenTargets


class GoAnnotation(Struct):
    id: Field[str] = field(
        definition=FieldDefinition("The GO CURIE of the annotation."),
        meaning=Omitted,
    )
    aspect: Field[str] = field(
        definition=FieldDefinition(
            "The GO aspect code: P process, C component, F function."
        ),
        meaning=Omitted,
    )
    evidence: Field[str] = field(
        definition=FieldDefinition("The GO evidence code stated."),
        meaning=Omitted,
    )
    gene_product: Field[str] = field(
        name="geneProduct",
        definition=FieldDefinition("The gene product the annotation names."),
        meaning=Omitted,
    )
    eco_id: Field[str] = field(
        name="ecoId",
        definition=FieldDefinition("The Evidence and Conclusion Ontology id."),
        meaning=Omitted,
    )


class PathwayAnnotation(Struct):
    pathway_id: Field[str] = field(
        name="pathwayId",
        definition=FieldDefinition("The Reactome stable identifier."),
        meaning=Omitted,
    )
    pathway: Field[str] = field(
        definition=FieldDefinition("The pathway name stated."),
        meaning=Omitted,
    )
    top_level_term: Field[str] = field(
        name="topLevelTerm",
        definition=FieldDefinition("The top-level Reactome category stated."),
        meaning=Omitted,
    )


class LabelSource(Struct):
    label: Field[str] = field(
        definition=FieldDefinition("The label stated."),
        meaning=Omitted,
    )
    source: Field[str] = field(
        definition=FieldDefinition("The source the label is stated by."),
        meaning=Omitted,
    )


class TargetXref(Struct):
    id: Field[str] = field(
        definition=FieldDefinition("The cross-reference identifier stated."),
        meaning=Omitted,
    )
    source: Field[str] = field(
        definition=FieldDefinition("The source the cross-reference is stated by."),
        meaning=Omitted,
    )


class GenomicLocation(Struct):
    chromosome: Field[str] = field(
        definition=FieldDefinition("The chromosome the location states."),
        meaning=Omitted,
    )
    start: Field[int] = field(
        name="start",
        definition=FieldDefinition("The start position stated."),
        meaning=Omitted,
    )
    end: Field[int] = field(
        name="end",
        definition=FieldDefinition("The end position stated."),
        meaning=Omitted,
    )
    strand: Field[int] = field(
        definition=FieldDefinition("The strand code stated."),
        meaning=Omitted,
    )


class CanonicalTranscript(Struct):
    id: Field[str] = field(
        definition=FieldDefinition("The transcript identifier stated."),
        meaning=Omitted,
    )
    chromosome: Field[str] = field(
        definition=FieldDefinition("The chromosome stated."),
        meaning=Omitted,
    )
    start: Field[int] = field(name="start", definition=FieldDefinition("The start stated."), meaning=Omitted)
    end: Field[int] = field(name="end", definition=FieldDefinition("The end stated."), meaning=Omitted)
    strand: Field[str] = field(definition=FieldDefinition("The strand stated."), meaning=Omitted)


class SubcellularLocation(Struct):
    location: Field[str] = field(
        name="location",
        definition=FieldDefinition("The subcellular location stated."),
        meaning=Omitted,
    )
    source: Field[str] = field(
        definition=FieldDefinition("The source the location is stated by."),
        meaning=Omitted,
    )


class TargetClass(Struct):
    id: Field[int] = field(definition=FieldDefinition("The class identifier stated."), meaning=Omitted)
    label: Field[str] = field(definition=FieldDefinition("The class label stated."), meaning=Omitted)
    level: Field[str] = field(definition=FieldDefinition("The class level stated."), meaning=Omitted)


class ChemicalProbe(Struct):
    id: Field[str] = field(definition=FieldDefinition("The probe identifier stated."), meaning=Omitted)
    drug_id: Field[str] = field(name="drugId", definition=FieldDefinition("The probe drug identifier stated."), meaning=Omitted)
    is_high_quality: Field[bool] = field(name="isHighQuality", definition=FieldDefinition("Whether the probe is high quality."), meaning=Omitted)


class Homologue(Struct):
    species_id: Field[str] = field(name="speciesId", definition=FieldDefinition("The species identifier stated."), meaning=Omitted)
    species_name: Field[str] = field(name="speciesName", definition=FieldDefinition("The species name stated."), meaning=Omitted)
    homology_type: Field[str] = field(name="homologyType", definition=FieldDefinition("The homology type stated."), meaning=Omitted)
    target_gene_id: Field[str] = field(name="targetGeneId", definition=FieldDefinition("The homologue gene identifier stated."), meaning=Omitted)
    target_gene_symbol: Field[str] = field(name="targetGeneSymbol", definition=FieldDefinition("The homologue gene symbol stated."), meaning=Omitted)
    priority: Field[int] = field(definition=FieldDefinition("The priority stated."), meaning=Omitted)


class Tractability(Struct):
    modality: Field[str] = field(definition=FieldDefinition("The modality stated."), meaning=Omitted)
    id: Field[str] = field(definition=FieldDefinition("The tractability identifier stated."), meaning=Omitted)
    value: Field[bool] = field(definition=FieldDefinition("The tractability value stated."), meaning=Omitted)


class SafetyLiability(Struct):
    event: Field[str] = field(name="event", definition=FieldDefinition("The safety event stated."), meaning=Omitted)
    event_id: Field[str] = field(name="eventId", definition=FieldDefinition("The safety event identifier stated."), meaning=Omitted)
    datasource: Field[str] = field(definition=FieldDefinition("The datasource stated."), meaning=Omitted)
    literature: Field[str] = field(definition=FieldDefinition("The literature reference stated."), meaning=Omitted)
    url: Field[str] = field(definition=FieldDefinition("The url stated."), meaning=Omitted)


class TargetConstraint(Struct):
    constraint_type: Field[str] = field(name="constraintType", definition=FieldDefinition("The constraint type stated."), meaning=Omitted)
    score: Field[float] = field(definition=FieldDefinition("The constraint score stated."), meaning=Omitted)
    oe: Field[float] = field(definition=FieldDefinition("The observed/expected ratio stated."), meaning=Omitted)


class TargetEnablingPackage(Struct):
    description: Field[str] = field(definition=FieldDefinition("The package description stated."), meaning=Omitted)
    therapeutic_area: Field[str] = field(name="therapeuticArea", definition=FieldDefinition("The therapeutic area stated."), meaning=Omitted)
    url: Field[str] = field(definition=FieldDefinition("The package url stated."), meaning=Omitted)


class ProteinId(Struct):
    id: Field[str] = field(definition=FieldDefinition("The protein identifier stated."), meaning=Omitted)
    source: Field[str] = field(definition=FieldDefinition("The source the identifier is stated by."), meaning=Omitted)


class HallmarkAttribute(Struct):
    description: Field[str] = field(definition=FieldDefinition("The hallmark attribute description stated."), meaning=Omitted)
    attribute_name: Field[str] = field(name="attribute_name", definition=FieldDefinition("The hallmark attribute name stated."), meaning=Omitted)


class CancerHallmark(Struct):
    label: Field[str] = field(name="label", definition=FieldDefinition("The cancer hallmark label stated."), meaning=Omitted)
    impact: Field[str] = field(definition=FieldDefinition("The cancer hallmark impact stated."), meaning=Omitted)


class Hallmarks(Struct):
    attributes: Field[Array[HallmarkAttribute]] = field(
        definition=FieldDefinition("The hallmark attributes stated."),
        meaning=Omitted,
    )
    cancer_hallmarks: Field[Array[CancerHallmark]] = field(
        name="cancerHallmarks",
        definition=FieldDefinition("The cancer hallmarks stated."),
        meaning=Omitted,
    )


class OpenTargetsTargets(SourceRelation[OpenTargets]):
    options = SourceRelationOptions(
        name="ot_targets",
        contract=Contract(
            definition=Definition(
                grain="one row per Open Targets target",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the Ensembl-keyed gene register the disease-gene "
                    "connection reads.",
                    limitations=(
                        Limitation(
                            "It carries only targets Open Targets lists; other genes "
                            "are absent."
                        ),
                    ),
                ),
                claims=(
                    Claim("The identifier is an Ensembl gene id."),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=FieldDefinition("The Ensembl gene identifier."),
        meaning=Omitted,
    )
    symbol: Field[str] = field(
        name="approvedSymbol",
        definition=FieldDefinition("The approved gene symbol."),
        meaning=Omitted,
    )
    approved_name: Field[str] = field(
        name="approvedName",
        definition=FieldDefinition("The approved gene name."),
        meaning=Omitted,
    )
    go: Field[Array[GoAnnotation]] = field(
        definition=FieldDefinition(
            "The GO annotations the platform lists for the target."
        ),
        meaning=Omitted,
    )
    pathways: Field[Array[PathwayAnnotation]] = field(
        definition=FieldDefinition(
            "The Reactome pathways the platform lists for the target."
        ),
        meaning=Omitted,
    )
    biotype: Field[str] = field(
        definition=FieldDefinition("The gene biotype the platform states."),
        meaning=Omitted,
    )
    transcript_ids: Field[Array[str]] = field(
        name="transcriptIds",
        definition=FieldDefinition("The transcript identifiers the platform states."),
        meaning=Omitted,
    )
    alternative_genes: Field[Array[str]] = field(
        name="alternativeGenes",
        definition=FieldDefinition("The alternative gene identifiers stated."),
        meaning=Omitted,
    )
    function_descriptions: Field[Array[str]] = field(
        name="functionDescriptions",
        definition=FieldDefinition("The function descriptions the platform states."),
        meaning=Omitted,
    )
    canonical_exons: Field[Array[str]] = field(
        name="canonicalExons",
        definition=FieldDefinition("The canonical exon identifiers stated."),
        meaning=Omitted,
    )
    obsolete_symbols: Field[Array[LabelSource]] = field(
        name="obsoleteSymbols",
        definition=FieldDefinition("The obsolete symbols the platform states."),
        meaning=Omitted,
    )
    obsolete_names: Field[Array[LabelSource]] = field(
        name="obsoleteNames",
        definition=FieldDefinition("The obsolete names the platform states."),
        meaning=Omitted,
    )
    db_xrefs: Field[Array[TargetXref]] = field(
        name="dbXrefs",
        definition=FieldDefinition("The cross-references the platform states."),
        meaning=Omitted,
    )
    tss: Field[int] = field(
        definition=FieldDefinition("The transcription start site the platform states."),
        meaning=Omitted,
    )

    genomic_location: Field[GenomicLocation] = field(
        name="genomicLocation",
        definition=FieldDefinition("The genomic location the platform states."),
        meaning=Omitted,
    )
    canonical_transcript: Field[CanonicalTranscript] = field(
        name="canonicalTranscript",
        definition=FieldDefinition("The canonical transcript stated."),
        meaning=Omitted,
    )
    synonyms: Field[Array[LabelSource]] = field(
        definition=FieldDefinition("The synonyms the platform states."),
        meaning=Omitted,
    )
    symbol_synonyms: Field[Array[LabelSource]] = field(
        name="symbolSynonyms",
        definition=FieldDefinition("The symbol synonyms the platform states."),
        meaning=Omitted,
    )
    name_synonyms: Field[Array[LabelSource]] = field(
        name="nameSynonyms",
        definition=FieldDefinition("The name synonyms the platform states."),
        meaning=Omitted,
    )
    subcellular_locations: Field[Array[SubcellularLocation]] = field(
        name="subcellularLocations",
        definition=FieldDefinition("The subcellular locations stated."),
        meaning=Omitted,
    )
    target_class: Field[Array[TargetClass]] = field(
        name="targetClass",
        definition=FieldDefinition("The target classes stated."),
        meaning=Omitted,
    )
    chemical_probes: Field[Array[ChemicalProbe]] = field(
        name="chemicalProbes",
        definition=FieldDefinition("The chemical probes stated."),
        meaning=Omitted,
    )
    homologues: Field[Array[Homologue]] = field(
        definition=FieldDefinition("The homologues stated."),
        meaning=Omitted,
    )
    tractability: Field[Array[Tractability]] = field(
        definition=FieldDefinition("The tractability assertions stated."),
        meaning=Omitted,
    )
    safety_liabilities: Field[Array[SafetyLiability]] = field(
        name="safetyLiabilities",
        definition=FieldDefinition("The safety liabilities stated."),
        meaning=Omitted,
    )
    constraints: Field[Array[TargetConstraint]] = field(
        name="constraint",
        definition=FieldDefinition("The constraint scores stated."),
        meaning=Omitted,
    )
    tep: Field[TargetEnablingPackage] = field(
        name="tep",
        definition=FieldDefinition("The target-enabling package stated."),
        meaning=Omitted,
    )
    protein_ids: Field[Array[ProteinId]] = field(
        name="proteinIds",
        definition=FieldDefinition("The protein identifiers stated."),
        meaning=Omitted,
    )
    hallmarks: Field[Hallmarks] = field(
        definition=FieldDefinition("The hallmarks stated."),
        meaning=Omitted,
    )

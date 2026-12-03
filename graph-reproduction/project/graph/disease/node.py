"""disease record."""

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


class DiseaseNode(Node):

    options = NodeOptions(
        name="disease",
        meaning=Meaning(
            purpose=Purpose(
                "Use a disease record as the clinical entity a consumer traverses to when following gene, drug, phenotype or exposure connections.",
                limitations=(Limitation("Two diseases that share a name are distinct records; a name is not identity."),),
            ),
            claims=(Claim("A disease record is identified by the Open Targets disease identifier where a crosswalk resolves one, and by the source identifier otherwise."),),
        ),
    )

    name: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The disease label as the contributing source writes it."),)),
    )

    sources: PropertySlot[Array[str]] = property(
        meaning=Meaning(
            claims=(Claim("The datasets that contributed the record."),),
        ),
    )
    description: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The disease description the source states."),)),
    )
    code: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The disease code the source states."),)),
    )
    xrefs: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The cross-references the source states."),)),
    )
    exact_synonyms: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The exact synonyms the source states."),)),
    )
    related_synonyms: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The related synonyms the source states."),)),
    )
    narrow_synonyms: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The narrow synonyms the source states."),)),
    )
    broad_synonyms: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The broad synonyms the source states."),)),
    )
    obsolete_terms: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The obsolete terms the source states."),)),
    )
    obsolete_xrefs: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The obsolete cross-references the source states."),)),
    )
    therapeutic_areas: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The therapeutic areas the source states."),)),
    )
    umls_cui: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The UMLS concept identifier a contributing source states for the disease."),)),
    )
    concept_ids: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The UMLS concept numbers a contributing source states for the disease."),)),
    )
    concept_names: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The concept names a contributing source states for the disease."),)),
    )
    snomed_concept_ids: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The SNOMED concept identifiers a contributing source states for the disease."),)),
    )
    snomed_full_names: PropertySlot[Array[str] | None] = property(
        meaning=Meaning(claims=(Claim("The SNOMED fully specified names a contributing source states for the disease."),)),
    )
    cui_semantic_type: PropertySlot[str | None] = property(
        meaning=Meaning(claims=(Claim("The UMLS semantic type a contributing source states for the disease."),)),
    )

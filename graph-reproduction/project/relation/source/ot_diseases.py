"""Open Targets diseases: the disease register."""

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


class DiseaseSynonyms(Struct):
    exact: Field[Array[str]] = field(
        name="hasExactSynonym",
        definition=FieldDefinition("The exact synonyms the platform states."),
        meaning=Omitted,
    )
    related: Field[Array[str]] = field(
        name="hasRelatedSynonym",
        definition=FieldDefinition("The related synonyms the platform states."),
        meaning=Omitted,
    )
    narrow: Field[Array[str]] = field(
        name="hasNarrowSynonym",
        definition=FieldDefinition("The narrow synonyms the platform states."),
        meaning=Omitted,
    )
    broad: Field[Array[str]] = field(
        name="hasBroadSynonym",
        definition=FieldDefinition("The broad synonyms the platform states."),
        meaning=Omitted,
    )


class OpenTargetsDiseases(SourceRelation[OpenTargets]):
    options = SourceRelationOptions(
        name="ot_diseases",
        contract=Contract(
            definition=Definition(
                grain="one row per Open Targets disease",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the disease register the disease-gene connection reads.",
                    limitations=(
                        Limitation(
                            "The identifier is the Open Targets disease id (an "
                            "ontology CURIE), not a resolved MONDO id."
                        ),
                    ),
                ),
                claims=(
                    Claim("Each row is one disease concept."),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=FieldDefinition("The Open Targets disease identifier."),
        meaning=Omitted,
    )
    name: Field[str] = field(
        definition=FieldDefinition("The disease display name."),
        meaning=Omitted,
    )
    parents: Field[Array[str]] = field(
        definition=FieldDefinition(
            "The immediate parent disease identifiers the platform states."
        ),
        meaning=Omitted,
    )
    db_xrefs: Field[Array[str]] = field(
        name="dbXRefs",
        definition=FieldDefinition(
            "The cross-references the platform states, each a namespace and id."
        ),
        meaning=Omitted,
    )
    description: Field[str] = field(
        definition=FieldDefinition("The disease description the platform states."),
        meaning=Omitted,
    )
    code: Field[str] = field(
        definition=FieldDefinition("The disease code the platform states."),
        meaning=Omitted,
    )
    synonyms: Field[DiseaseSynonyms] = field(
        definition=FieldDefinition("The synonym groups the platform states."),
        meaning=Omitted,
    )
    obsolete_terms: Field[Array[str]] = field(
        name="obsoleteTerms",
        definition=FieldDefinition("The obsolete terms the platform states."),
        meaning=Omitted,
    )
    obsolete_xrefs: Field[Array[str]] = field(
        name="obsoleteXRefs",
        definition=FieldDefinition("The obsolete cross-references the platform states."),
        meaning=Omitted,
    )
    therapeutic_areas: Field[Array[str]] = field(
        name="therapeuticAreas",
        definition=FieldDefinition("The therapeutic areas the platform states."),
        meaning=Omitted,
    )

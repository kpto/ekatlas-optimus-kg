"""The Uberon human-view term source relation."""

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
    field,
)

from project.asset.uberon import Uberon


class UberonTerms(SourceRelation[Uberon]):
    options = SourceRelationOptions(
        name="uberon_terms",
        contract=Contract(
            definition=Definition(
                grain="one row per Uberon or CL class",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the anatomical term identities and labels the anatomy "
                    "record reads.",
                    limitations=(
                        Limitation(
                            "The human view also holds imported CL classes; the "
                            "identifier states which ontology a term belongs to."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row names one anatomical class."),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=FieldDefinition("The class CURIE."),
        meaning=Omitted,
    )
    label: Field[str] = field(
        definition=FieldDefinition("The class label stated."),
        meaning=Omitted,
    )
    definition: Field[str] = field(
        definition=FieldDefinition("The class definition stated."),
        meaning=Omitted,
    )
    xrefs: Field[Array[str]] = field(
        definition=FieldDefinition(
            "The cross-references the class states, each a namespace and id."
        ),
        meaning=Omitted,
    )
    synonyms: Field[Array[str]] = field(
        definition=FieldDefinition("The synonym labels the class states."),
        meaning=Omitted,
    )


"""The Human Phenotype Ontology term source relation."""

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

from project.asset.human_phenotype import HumanPhenotype


class HpTerms(SourceRelation[HumanPhenotype]):
    options = SourceRelationOptions(
        name="hp_terms",
        contract=Contract(
            definition=Definition(
                grain="one row per HPO class",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the phenotype term identities and labels the phenotype "
                    "record reads.",
                    limitations=(
                        Limitation(
                            "The file also holds non-HPO classes from imported "
                            "ontologies; the identifier states which."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row names one HPO class."),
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
    xrefs: Field[Array[str]] = field(
        definition=FieldDefinition(
            "The cross-references the term states, each a namespace and id."
        ),
        meaning=Omitted,
    )
    definition: Field[str] = field(
        definition=FieldDefinition("The class definition stated."),
        meaning=Omitted,
    )
    synonyms: Field[Array[str]] = field(
        definition=FieldDefinition("The synonym labels the class states."),
        meaning=Omitted,
    )
    exact_synonyms: Field[Array[str]] = field(
        definition=FieldDefinition("The exact synonyms the class states."),
        meaning=Omitted,
    )
    related_synonyms: Field[Array[str]] = field(
        definition=FieldDefinition("The related synonyms the class states."),
        meaning=Omitted,
    )
    narrow_synonyms: Field[Array[str]] = field(
        definition=FieldDefinition("The narrow synonyms the class states."),
        meaning=Omitted,
    )
    broad_synonyms: Field[Array[str]] = field(
        definition=FieldDefinition("The broad synonyms the class states."),
        meaning=Omitted,
    )

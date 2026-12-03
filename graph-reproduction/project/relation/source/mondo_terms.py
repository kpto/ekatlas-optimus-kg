"""The Mondo disease-ontology term source relation."""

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

from project.asset.mondo import Mondo


class MondoTerms(SourceRelation[Mondo]):
    options = SourceRelationOptions(
        name="mondo_terms",
        contract=Contract(
            definition=Definition(
                grain="one row per class the release states",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the disease class identities, labels, definitions and "
                    "stated cross-references the disease record and its MeSH-keyed "
                    "connection read.",
                    limitations=(
                        Limitation(
                            "The release embeds classes imported from other "
                            "ontologies; the identifier's namespace states which, "
                            "and the classes are not reshaped here."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row names one class the release states."),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=FieldDefinition(
            "The class identifier in the release's own local spelling."
        ),
        meaning=Omitted,
    )
    name: Field[str] = field(
        definition=FieldDefinition("The class label stated."),
        meaning=Omitted,
    )
    definition: Field[str] = field(
        definition=FieldDefinition("The class definition stated."),
        meaning=Omitted,
    )
    xrefs: Field[Array[str]] = field(
        definition=FieldDefinition(
            "The cross-references the term states, each a namespace and id."
        ),
        meaning=Omitted,
    )
    deprecated: Field[bool] = field(
        definition=FieldDefinition(
            "Whether the release marks the class deprecated."
        ),
        meaning=Omitted,
    )

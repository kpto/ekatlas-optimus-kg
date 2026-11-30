"""The Human Phenotype Ontology term source relation."""

from ekatlas import (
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

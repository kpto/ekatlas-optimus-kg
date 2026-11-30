"""The Gene Ontology term source relation."""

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

from project.asset.gene_ontology import GeneOntology


class GoTerms(SourceRelation[GeneOntology]):
    options = SourceRelationOptions(
        name="go_terms",
        contract=Contract(
            definition=Definition(
                grain="one row per Gene Ontology class",
                identity=("id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Supply the term identities, labels and namespaces the "
                    "process, component and function records read.",
                    limitations=(
                        Limitation(
                            "A term's namespace is stated by the ontology; it is "
                            "not inferred from the identifier."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row names one GO class and its namespace."),
                ),
            ),
        ),
    )

    id: Field[str] = field(
        definition=FieldDefinition("The GO CURIE."),
        meaning=Omitted,
    )
    label: Field[str] = field(
        definition=FieldDefinition("The class label stated."),
        meaning=Omitted,
    )
    namespace: Field[str] = field(
        definition=FieldDefinition(
            "The class namespace: biological_process, cellular_component or "
            "molecular_function."
        ),
        meaning=Omitted,
    )

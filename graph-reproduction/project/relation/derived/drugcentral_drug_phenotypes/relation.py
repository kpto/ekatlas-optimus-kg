"""Each DrugCentral clinical relationship that names an HPO phenotype."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)

from project.expression.clinical_relationship import clinical_relationship
from project.relation.derived.drugcentral_drug_phenotypes._rows import (
    RelationshipIdentifiers,
)
from project.relation.derived.phenotype_identity.relation import PhenotypeIdentity

relationships = RelationshipIdentifiers.row_source()
phenotypes = PhenotypeIdentity.row_source()

rows = relationships.join(
    phenotypes,
    on=lambda relationship, phenotype: (relationship.umls_cui, phenotype.umls_id),
    how="inner",
).where(
    lambda row: row.left.extract(lambda relationship: relationship.relationship_name)
    .alter_rows()
    .drop_null()
    .equals("indication")
    .or_(
        row.left.extract(lambda relationship: relationship.relationship_name)
        .alter_rows()
        .drop_null()
        .equals("contraindication")
    )
    .or_(
        row.left.extract(lambda relationship: relationship.relationship_name)
        .alter_rows()
        .drop_null()
        .equals("off-label")
    )
)


class DrugcentralDrugPhenotypes(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="drugcentral_drug_phenotypes",
        contract=Contract(
            definition=Definition(
                grain="one row per relationship, drug and canonical phenotype",
                identity=("drug_disease_id", "drug_id", "phenotype_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each DrugCentral contraindication, indication and "
                    "off-label relationship whose concept the HPO crosswalk places "
                    "in the phenotype identity space, for the drug-phenotype "
                    "connection.",
                    limitations=(
                        Limitation(
                            "Only relationships whose concept states a UMLS "
                            "cross-reference the HPO term states supply a row; a "
                            "relationship the crosswalk does not resolve is not "
                            "published under a guessed phenotype."
                        ),
                        Limitation(
                            "A relationship is a source assertion about a use or "
                            "risk, not an observed adverse outcome."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "A relationship's drug is the ChEMBL identifier its "
                        "structure states and its phenotype is the HPO term the UMLS "
                        "cross-reference denotes."
                    ),
                    Claim(
                        "The relationship name maps to INDICATION, "
                        "CONTRAINDICATION or OFF_LABEL_USE; no other name is "
                        "published."
                    ),
                ),
            ),
        ),
    )

    drug_id = computed_field(
        rows.shape.left.extract(lambda relationship: relationship.drug_id),
        definition=FieldDefinition("The ChEMBL molecule identifier."),
        meaning=Omitted,
    )
    phenotype_id = computed_field(
        rows.shape.right.extract(lambda phenotype: phenotype.hp_id),
        definition=FieldDefinition("The HPO phenotype identifier."),
        meaning=Omitted,
    )
    drug_disease_id = computed_field(
        rows.shape.left.extract(lambda relationship: relationship.relationship_id),
        definition=FieldDefinition("The DrugCentral relationship identifier."),
        meaning=Omitted,
    )
    structure_id = computed_field(
        rows.shape.left.extract(lambda relationship: relationship.struct_id),
        definition=FieldDefinition("The DrugCentral structure identifier."),
        meaning=Omitted,
    )
    relation = computed_field(
        rows.shape.left.extract(lambda relationship: relationship.relationship_name)
        .alter_rows()
        .drop_null()
        .custom_op(clinical_relationship),
        definition=FieldDefinition(
            "The graph relation the source relationship name maps to."
        ),
        meaning=Omitted,
    )

"""Each DrugCentral therapeutic-use relationship in the graph's identity space."""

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
from project.relation.derived.disease_identity.relation import DiseaseIdentity
from project.relation.derived.drugcentral_drug_diseases._rows import (
    RelationshipIdentifiers,
)

relationships = RelationshipIdentifiers.row_source()
# The disease crosswalk is the disease partition; the platform states phenotype,
# process and anatomy concepts in the same register under their own namespaces, so
# a DrugCentral concept those namespaces hold is read by the drug-phenotype or
# drug-process connection instead.
diseases = DiseaseIdentity.row_source().where(
    lambda disease: disease.disease_id.alter_rows().drop_null()
    .before_separator("_").equals("HP").not_()
    .and_(
        disease.disease_id.alter_rows().drop_null()
        .before_separator("_").equals("GO").not_()
    )
    .and_(
        disease.disease_id.alter_rows().drop_null()
        .before_separator("_").equals("UBERON").not_()
    )
)

rows = relationships.join(
    diseases,
    on=lambda relationship, disease: (relationship.umls_cui, disease.umls_id),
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


class DrugcentralDrugDiseases(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="drugcentral_drug_diseases",
        contract=Contract(
            definition=Definition(
                grain="one row per relationship, drug and canonical disease",
                identity=("drug_disease_id", "drug_id", "disease_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read each DrugCentral contraindication, indication and "
                    "off-label relationship as a drug-disease assertion in the "
                    "graph's drug and disease identity space, for the drug-disease "
                    "connection.",
                    limitations=(
                        Limitation(
                            "Only relationships whose disease states a UMLS "
                            "cross-reference the disease register resolves supply a "
                            "row; a relationship the crosswalk does not resolve is "
                            "not published under a guessed disease."
                        ),
                        Limitation(
                            "The platform states phenotype, process and anatomy "
                            "concepts in the same register; a concept the crosswalk "
                            "places in one of those namespaces is not a disease and "
                            "supplies no row here."
                        ),
                        Limitation(
                            "The archive's `reduce` relationship is not a "
                            "therapeutic-use assertion and supplies no row."
                        ),
                        Limitation(
                            "A relationship is a source assertion about a use, not "
                            "an approved label."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "A relationship's drug is the ChEMBL identifier its "
                        "structure states and its disease is the canonical disease "
                        "the UMLS cross-reference denotes."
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
    disease_id = computed_field(
        rows.shape.right.extract(lambda disease: disease.disease_id),
        definition=FieldDefinition("The canonical disease identifier."),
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

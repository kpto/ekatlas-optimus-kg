"""The Open Targets Platform asset: genes, diseases and their associations."""

from pathlib import Path

from ekatlas import (
    Asset,
    AssetAuthority,
    AssetLayout,
    AssetOptions,
    AssetProfile,
    Claim,
    Limitation,
    Meaning,
    Purpose,
)


class OpenTargets(Asset):

    options = AssetOptions(
        name="open_targets",
        version="24.09",
        profile=AssetProfile(
            subject="target-disease evidence",
            coverage="targets, diseases and their aggregate associations",
            authority=AssetAuthority.PRIMARY,
            basis="Open Targets Platform parquet release",
        ),
        layout=AssetLayout(
            kind="parquet",
            locator=str(Path(__file__).parents[3] / "sources" / "open_targets"),
            format="parquet",
            members={
                "ot_targets": "target/*.parquet",
                "ot_diseases": "disease/disease.parquet",
                "ot_associations": "association_by_overall_indirect/*.parquet",
                "ot_drug_molecules": "drug_molecule/*.parquet",
                "ot_drug_indications": "drug_indication/*.parquet",
                "ot_drug_mechanisms": "drug_mechanism_of_action/*.parquet",
                "ot_disease_phenotypes": "disease_phenotype/*.parquet",
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Supply the targets, diseases, molecules, mechanisms, indications "
                "and associations the graph reads for its cross-domain connections.",
                limitations=(
                    Limitation(
                        "The platform aggregates many resources; its per-datasource "
                        "evidence is not carried here, only the aggregate score and "
                        "the platform's own annotations."
                    ),
                ),
            ),
            claims=(
                Claim("Each target is an Ensembl gene and each disease an ontology id."),
            ),
        ),
    )

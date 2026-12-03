"""The reproduction's composition: its blueprint and workflow.

The graph's purpose names its consumers. A researcher who reviews and diffs the
connection records reads the JSON Lines file target; a columnar consumer reads the
two flat Parquet tables; and a consumer that walks a path reads the largest
connected component. Six project-local adapters decode the formats the bundled
reader cannot (OBO-graph JSON, the disease-ontology OBO-graph JSON, the PrimeKG
quoted edge list, the headerless Reactome text, the commented CTD CSV and the
DrugCentral PostgreSQL dump), project-local value operations normalise a source
identifier (`trim_text`), flatten a nested reference list (`flatten_items`),
classify a stated age (`age_bucket`) and resolve a clinical relationship name
(`clinical_relationship`), one project-local relation operation aggregates the
DrugCentral concept attributes per canonical node, and project-local passes apply
the relation-space collapse and write the Parquet and largest-component targets.
"""

from pathlib import Path

from ekatlas import (
    DEFAULT_OPERATIONS,
    DEFAULT_TOOLCHAIN,
    Blueprint,
    Workflow,
    default_languages,
    default_toolchain,
)
from ekatlas.distribution import (
    DeduplicationPlanner,
    DuckDbInstructionEmitter,
    DuckDbSqlEmitter,
    ExpressionsLanguage,
    FileConfiguration,
    FilePlanner,
    MergingConfiguration,
    MergingPlanner,
)

from project.expression.age_bucket import AGE_BUCKET
from project.expression.clinical_relationship import CLINICAL_RELATIONSHIP
from project.expression.flatten_items import FLATTEN_ITEMS
from project.expression.trim_text import TRIM_TEXT
from project.graph.anatomy.node import AnatomyNode
from project.graph.biological_process.node import BiologicalProcessNode
from project.graph.cellular_component.node import CellularComponentNode
from project.graph.disease.node import DiseaseNode
from project.graph.drug.node import DrugNode
from project.graph.exposure.node import ExposureNode
from project.graph.gene.node import GeneNode
from project.graph.molecular_function.node import MolecularFunctionNode
from project.graph.pathway.node import PathwayNode
from project.graph.phenotype.node import PhenotypeNode
from project.modules.age_bucket_emitter import AgeBucketEmitter
from project.modules.aggregate_concept_attributes import (
    AggregateConceptAttributesEmitter,
)
from project.modules.clinical_relationship_emitter import (
    ClinicalRelationshipEmitter,
)
from project.modules.ctd import CtdExecutor, CtdPlanner
from project.modules.drugcentral import DrugcentralExecutor, DrugcentralPlanner
from project.modules.flatten_items_emitter import FlattenItemsEmitter
from project.modules.largest_component import (
    LargestComponentExecutor,
    LargestComponentPlanner,
)
from project.modules.mondo import MondoExecutor, MondoPlanner
from project.modules.obo_json import OboJsonExecutor, OboJsonPlanner
from project.modules.parquet_output import ParquetExecutor, ParquetPlanner
from project.modules.prime_kg import PrimeKgExecutor, PrimeKgPlanner
from project.modules.reactome import ReactomeExecutor, ReactomePlanner
from project.modules.relation_collapse import (
    RelationCollapseExecutor,
    RelationCollapsePlanner,
)
from project.modules.trim_text_emitter import TrimTextEmitter

ROOT = Path(__file__).parent

expressions = ExpressionsLanguage(
    (
        *DEFAULT_OPERATIONS,
        TRIM_TEXT,
        FLATTEN_ITEMS,
        AGE_BUCKET,
        CLINICAL_RELATIONSHIP,
    )
)
languages = default_languages(expressions=expressions)

blueprint = Blueprint(namespace_path=ROOT, languages=languages)

engine = DuckDbSqlEmitter(
    instruction_emitter=DuckDbInstructionEmitter().with_operators(
        TrimTextEmitter(),
        FlattenItemsEmitter(),
        AgeBucketEmitter(),
        ClinicalRelationshipEmitter(),
    ).with_row_sources(AggregateConceptAttributesEmitter()),
)

toolchain = default_toolchain(
    languages=languages,
    planners=(
        # Two sources (HGNC, DisGeNET) can produce the same gene key, so the guard
        # is needed: keep it when two rows can produce one build_key.
        DeduplicationPlanner(),
        # Sources disagree on a node's label (an alias, a case), so an exact
        # duplicate step leaves several records for one key. Merging folds the
        # parallel same-key rows into one record, choosing the deterministic
        # representative; a node is one entity, so every node type is in scope.
        MergingPlanner(MergingConfiguration(components=(
            GeneNode,
            DiseaseNode,
            DrugNode,
            PhenotypeNode,
            AnatomyNode,
            ExposureNode,
            BiologicalProcessNode,
            CellularComponentNode,
            MolecularFunctionNode,
            PathwayNode,
        ))),
        # Every edge family is collapsed to one edge per ordered endpoint pair:
        # the relation-space invariant. The representative relation, the union of
        # sources, the retained assertions and the conflict flag are computed by
        # the project-local collapse step (project/modules/relation_collapse.py);
        # it replaces the per-edge merging that would only take a minimum.
        RelationCollapsePlanner(),
        OboJsonPlanner(),
        MondoPlanner(),
        PrimeKgPlanner(),
        ReactomePlanner(),
        CtdPlanner(),
        DrugcentralPlanner(),
        FilePlanner(FileConfiguration("graph.jsonl")),
        # Two more targets over the same records: a columnar consumer reads the
        # flat Parquet tables, and a traversal consumer reads the largest
        # connected component.
        ParquetPlanner(),
        LargestComponentPlanner(),
    ),
    executors=(
        *DEFAULT_TOOLCHAIN.executors,
        OboJsonExecutor(),
        MondoExecutor(),
        PrimeKgExecutor(),
        ReactomeExecutor(),
        CtdExecutor(),
        DrugcentralExecutor(),
        RelationCollapseExecutor(),
        ParquetExecutor(),
        LargestComponentExecutor(),
    ),
    engine=engine,
)

workflow = Workflow(
    blueprint=blueprint,
    toolchain=toolchain,
    output_directory=ROOT.parent / "build",
)

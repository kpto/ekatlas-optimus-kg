"""The full-scope project's composition: its blueprint and workflow.

The graph's purpose names a consumer: a researcher who reviews and diffs the
connection records. The file target is that consumer's output, so it is the one
target this project declares. Four project-local adapters decode the formats the
bundled reader cannot (OBO-graph JSON, the PrimeKG quoted edge list, the
headerless Reactome text and the commented CTD CSV), and one project-local value
operation recovers a GO CURIE from an unpadded term number.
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

from project.expression.go_curie import GO_CURIE
from project.graph.anatomy.node import AnatomyNode
from project.graph.biological_process.node import BiologicalProcessNode
from project.graph.cellular_component.node import CellularComponentNode
from project.graph.disease.node import DiseaseNode
from project.graph.drug.node import DrugNode
from project.graph.drug.mechanism__gene import DrugGeneEdge
from project.graph.exposure.node import ExposureNode
from project.graph.gene.node import GeneNode
from project.graph.molecular_function.node import MolecularFunctionNode
from project.graph.pathway.node import PathwayNode
from project.graph.phenotype.node import PhenotypeNode
from project.modules.ctd import CtdExecutor, CtdPlanner
from project.modules.go_curie_emitter import GoCurieEmitter
from project.modules.obo_json import OboJsonExecutor, OboJsonPlanner
from project.modules.prime_kg import PrimeKgExecutor, PrimeKgPlanner
from project.modules.reactome import ReactomeExecutor, ReactomePlanner

ROOT = Path(__file__).parent

expressions = ExpressionsLanguage((*DEFAULT_OPERATIONS, GO_CURIE))
languages = default_languages(expressions=expressions)

blueprint = Blueprint(namespace_path=ROOT, languages=languages)

engine = DuckDbSqlEmitter(
    instruction_emitter=DuckDbInstructionEmitter().with_operators(
        GoCurieEmitter(),
    ),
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
        # One edge family (drug-gene) keeps a single representative relation too,
        # so it is merged; the other edge families keep parallel facts.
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
            DrugGeneEdge,
        ))),
        OboJsonPlanner(),
        PrimeKgPlanner(),
        ReactomePlanner(),
        CtdPlanner(),
        FilePlanner(FileConfiguration("graph.jsonl")),
    ),
    executors=(
        *DEFAULT_TOOLCHAIN.executors,
        OboJsonExecutor(),
        PrimeKgExecutor(),
        ReactomeExecutor(),
        CtdExecutor(),
    ),
    engine=engine,
)

workflow = Workflow(
    blueprint=blueprint,
    toolchain=toolchain,
    output_directory=ROOT.parent / "build",
)

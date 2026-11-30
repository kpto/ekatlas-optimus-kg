"""The bounded project's composition: its blueprint and workflow.

The graph's purpose names a consumer: an analyst who reviews the drug-disease
evidence. The file target is that consumer's output, so it is the one target
this project declares.
"""

from pathlib import Path

from ekatlas import (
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
    FileConfiguration,
    FilePlanner,
)

from project.modules.collapse_mechanisms import CollapseMechanismsEmitter
from project.modules.onsides_zip import OnsidesZipExecutor, OnsidesZipPlanner

ROOT = Path(__file__).parent

languages = default_languages()

blueprint = Blueprint(namespace_path=ROOT, languages=languages)

engine = DuckDbSqlEmitter(
    instruction_emitter=DuckDbInstructionEmitter().with_row_sources(
        CollapseMechanismsEmitter(),
    ),
)

toolchain = default_toolchain(
    languages=languages,
    engine=engine,
    planners=(
        OnsidesZipPlanner(),
        # Several bindings emit a node from many rows (a disease from each of its
        # associations), so the guard keeps one node per build key.
        DeduplicationPlanner(),
        FilePlanner(FileConfiguration("graph.jsonl")),
    ),
    executors=(*DEFAULT_TOOLCHAIN.executors, OnsidesZipExecutor()),
)

workflow = Workflow(
    blueprint=blueprint,
    toolchain=toolchain,
    output_directory=ROOT.parent / "build",
)

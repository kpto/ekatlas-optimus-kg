"""The project compiles, and the empty graph builds end to end."""

from __future__ import annotations

from ekatlas import compile, create_blueprint, execute

from project.manifest import blueprint as blueprint_declaration
from project.manifest import workflow as workflow_declaration


def create_project_blueprint():
    """Build the blueprint the manifest declares; the CLI does this by default."""
    return create_blueprint(
        namespace_path=blueprint_declaration.namespace_path,
        bindings=blueprint_declaration.bindings,
        languages=blueprint_declaration.languages,
    )


def compile_project():
    """Compile the workflow the manifest declares."""
    return compile(
        blueprint=create_project_blueprint(),
        planners=workflow_declaration.planners,
        toolchain=workflow_declaration.toolchain,
    )


def test_the_project_compiles() -> None:
    assert create_project_blueprint().graph_declaration is not None
    assert compile_project() is not None


def test_the_graph_builds_and_writes_its_file_target(tmp_path) -> None:
    # Use the project's toolchain: the default executors cannot run a
    # project-local instruction kind.
    report = execute(
        compile_project(),
        output_directory=tmp_path,
        toolchain=workflow_declaration.toolchain,
    )
    assert report.succeeded
    # The project names a consumer that reads and diffs the records: the file
    # target is that consumer's output, so a file here is the design working.
    assert (tmp_path / "graph.jsonl").exists()

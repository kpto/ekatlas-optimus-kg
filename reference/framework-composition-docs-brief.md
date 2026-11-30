# Composition documentation brief

Audience: the documentation-writing agent for `kg-build-system`.

This brief comes from an implementation attempt that added a framework
ingestion primitive. The primitive compiled and passed tests, but it encoded the
wrong composition model. The purpose of this brief is to make that model
explicit in the docs so the next implementer does not repeat the mistake.

Validate the design claims below with the maintainer before publishing them.
Treat the existing `IngestSpec.depends_on` shape as a known deviation, not as the
intended pattern.

## The principle to document

> Steps do not depend on each other. They declare artifact ports. The assembler
> matches input patterns to output types. Their artifacts make the workflow
> runnable.

The maintainer's phrasing:

> In my design steps don't depend on each other, they happen to form a runnable
> workflow.

The docs must make this rule discoverable from the public surface. A reader
should not need to study `_matched_types`, `_build_inputs`, or other private
assembler methods to learn it.

## The wrong mental model

An implementer can read the public planner APIs and infer a conventional task
DAG:

```text
producer step ──► consumer step
```

That inference is reinforced by API names such as `Input`, `Step.inputs`,
`rank`, and `assembly_preference`. It is also reinforced by any docs that use
the word "dependency" without defining which kind is meant.

The wrong implementation shape is:

```python
Input(
    ArtifactPattern.of("ingest", "step", "ctd"),
    Key(("ctd",)),
    "ctd",
)
```

This compiles. It looks like a normal input. It is actually a named-step
ordering dependency.

A named-step barrier has the same problem:

```python
ingest.complete(
    inputs=(ingest.hgnc, ingest.mondo, ingest.ctd, ...)
)
```

Adding a producer now requires editing the consumer.

## The right mental model

```text
planner
  contributes steps

step
  declares output artifact types
  declares input artifact patterns
  carries an instruction

assembler
  matches patterns to output types
  derives ports/openings
  derives execution order

executor
  runs the workflow
```

Fan-in is expressed by a pattern:

```text
ingest.a ─┐
ingest.b ─┼──► ingest.step.* ──► assemble
ingest.c ─┘
```

Adding `ingest.d` changes no consumer. The pattern matches it.

The right shape is:

```python
Input(
    ArtifactPattern.of("ingest", "step", "*"),
    Key(("sources",)),
    "sources",
)
```

## Invariants the docs should state

- Steps never name producer steps.
- Consumers declare artifact types or patterns, not step identities.
- Ordering is derived from artifact availability, output types and rank.
- Adding a producer must not require editing a consumer.
- `assembly_preference` is eagerness, not a dependency.
- `rank` is derived ordering, not a dependency edge.
- An exact step artifact may be consumed when the data itself is required;
  it must not be used solely to force ordering.
- A barrier, if needed, is a join over a pattern, not a list of named steps.
- "It compiles and the build runs" is not evidence that the wiring follows the
  design.

## Required documentation

### 1. A top-level "How composition works" page

Place it before module reference material. It should define:

- component
- planner
- step
- instruction
- artifact type
- artifact pattern
- output
- input
- opening
- port
- feeder
- rank
- assembly preference
- publication

It should contain the fan-in diagram and the invariant block above.

### 2. A task guide: "Adding a producer"

State the expected change surface:

```text
1. add one producer step/spec
2. declare its output artifact type
3. declare its published relations
4. do not edit downstream consumers
```

Include a checklist:

- Does the plan compile with the new producer?
- Does the consumer see it through the pattern?
- Did any consumer file change?
- Did any step list or barrier list change?

The last two must be "no".

### 3. A design-rules / antipatterns page

At minimum:

- Do not add `depends_on` to a producer declaration.
- Do not use a named-step artifact as an ordering edge.
- Do not use a named-step barrier.
- Do not use numeric priority to encode data availability.
- Do not make consumers enumerate producers.
- Do not require renumbering when a producer is added.

For each: show the wrong shape, explain why it compiles, show the artifact
replacement, and name the change scenario it breaks.

### 4. Public API docstrings

These must carry the contract without requiring private methods:

- `Input`: an artifact opening; it names a type or pattern, not a producer.
- `ArtifactPattern`: matches every producer of a compatible artifact type.
- `Step.inputs`: artifact openings resolved by the assembler.
- `Step.outputs`: artifact types this step makes available.
- `assembly_preference`: eagerness, not dependency.
- `rank`: derived order, not a dependency edge.

Add an explicit warning:

> An exact step artifact may be consumed when the data is required. Do not use
> it solely to force ordering.

### 5. Change-scenario guides

Architecture pages describe the steady state. Design rules are learned from
change. Add short guides for:

- adding a producer
- adding a consumer
- adding an optional producer
- splitting one producer into two
- deferring a step
- changing an artifact type
- adding a new phase or component
- removing a producer

Each should say which files should and should not change.

### 6. Fix "dependency" language

The docs must define the two meanings:

- data dependency through an artifact
- step ordering through a declared edge

Then state which one the framework supports:

> Data dependencies are expressed by artifact identity. The framework does not
> express step-to-step execution dependencies.

### 7. Make conformance tests discoverable

Link executable rules from the composition page. Suggested tests:

- `test_adding_a_producer_does_not_change_consumers`
- `test_pattern_consumer_sees_every_matching_producer`
- `test_exact_artifact_input_does_not_encode_ordering`
- `test_barrier_joins_a_pattern_not_a_step_list`

Tests are documentation that fails when the principle is violated.

## Current deviation to flag

The current framework change contains:

- `IngestSpec.depends_on`
- per-dependency exact-step inputs
- `ingest.complete` with one named input per ingest step
- `DuckDbSourcePlanner(requires=INGEST_DATA_PATTERN)` as a global gate

These are not the intended composition pattern. Do not document them as
recommended. The likely replacement is:

- `IngestSpec` declares produced artifact types
- `assemble` consumes `ingest.step.*` by pattern
- assembled model tables are published as the artifact types the source planner
  reads
- a barrier, if needed, joins the pattern rather than listing steps
- the global `requires` gate is removed; only actual consumers declare inputs

The open design question is how to align the data-root/asset-layout world with
artifact identity. The current gate is a bridge, not the target model.

## Acceptance questions

A developer should answer all of these without opening a private module:

1. What does a planner contribute?
2. What does a step declare?
3. How does a consumer find a producer?
4. What is derived rather than declared?
5. What must not change when I add a producer?
6. Where does ordering come from?
7. When is an exact artifact input appropriate?
8. What is an antipattern even though it compiles?

If the docs answer these, the composition principle is public. If they do not,
the private assembler is effectively part of the public contract.

# Framework composition: documentation observations

This note records how the framework's composition principle was misunderstood
while adding ingestion to `optimus-kg-model`, and what the documentation must
make explicit so the next developer or agent does not repeat the mistake.

It is written for the agent improving the `kg-build-system` documentation. It is
an observation record, not a design proposal for the graph model.

## 1. What was built

The project needed framework-native ingestion: raw releases had to be normalized
before any graph table was read. The framework change added:

- `IngestSpec`
- `IngestPlanner` and `IngestExecutor`
- an `ingest.complete` barrier
- Parquet output in the file target

The project then used:

```python
IngestPlanner(INGEST_SPECS)
DuckDbSourcePlanner(requires=INGEST_DATA_PATTERN)
```

and `IngestSpec` entries with:

```python
depends_on=("hgnc", "mondo", "hp", ...)
```

The result compiled, ran, audited valid, and passed tests. It also encoded a
step dependency graph, which is not the framework's composition model.

## 2. The principle as understood now

The framework composes by artifact identity:

```text
planner contributes steps
step declares output artifact types
step declares input artifact patterns
assembler matches input patterns to output types
assembler derives ports/openings and execution order
executor runs the resulting workflow
```

The invariants that follow are:

```text
Steps never name producer steps.
Consumers declare artifact types or patterns, not step identities.
Ordering is derived from artifact availability, output types and rank.
Adding a producer must not require editing a consumer.
Assembly preference and rank are not dependency declarations.
An exact step artifact is consumed only when the data itself is required,
not merely to force ordering.
```

The distinguishing test is:

> Add one producer. If a consumer planner must be edited, the composition is
> wrong.

## 3. The exact misunderstanding

This shape was treated as an ordering dependency:

```python
Input(
    ArtifactPattern.of(*step_type("ctd").key.segments),
    Key(("ctd",)),
    "ctd",
)
```

The intent was "run `ingest.ctd` before this step." The correct interpretation
of an input port is "consume the artifact produced by `ingest.ctd`." Those two
readings produce the same code but different consequences:

| Reading | Consequence |
| --- | --- |
| Step dependency | consumer knows producer identity; adding a producer edits consumers |
| Artifact opening | consumer knows only the artifact type; assembler wires producers |

The implementation also added a named barrier:

```text
ingest.complete takes one input per named ingest step
```

and a global gate:

```python
DuckDbSourcePlanner(requires=INGEST_DATA_PATTERN)
```

Both make the ingest group a prerequisite of unrelated source steps. That is the
opposite of local, artifact-driven wiring.

## 4. How the misunderstanding formed

### 4.1 Entry through a capability summary

The project handoff described the framework by capabilities:

- ingestion primitive
- relation bundle
- Parquet file target

That answers "what exists," not "how composition works." The composition rule
was not part of the entry model.

### 4.2 Reading public API shapes, not the assembler contract

The APIs read were:

```python
Step(inputs=..., outputs=..., instruction=...)
Input(type, key, name)
Output(type, key)
ArtifactPattern
assembly_preference
```

The familiar interpretation was applied:

```text
Input = prerequisite
Step = task node
rank = scheduler order
```

The APIs are shaped closely enough to a task DAG that this interpretation
compiles. Nothing in the public docstrings contradicted it.

### 4.3 Copying existing planner style

`FilePlanner` and `DuckDbSourcePlanner` declare inputs and outputs. That was read
as "steps depend on other steps," not "steps declare artifact ports."

### 4.4 Reading rank as scheduling, not artifact matching

`derive_ranks` and `assembly_preference` were read as ordering controls. The
artifact matching path — `_matched_types`, `_build_inputs`, `_index_ports` — was
not studied until after the design was challenged.

### 4.5 Generalizing from conventional data pipelines

The default prior was a DAG:

```text
producer → consumer
depends_on
topological order
```

The framework's model is close enough to that shape that the wrong model was
never falsified by compilation or tests.

### 4.6 Validating locally instead of architecturally

The build ran, the audit was valid, and tests passed. None of those checks asked
the design question:

> What must change when a producer is added?

The answer under the wrong model is "edit the consumer and the barrier list."
That is the signal the abstraction is wrong.

## 5. Why the principle was hidden in `optimus-kg-model`

The project is the first place a developer meets the framework. Several project
surfaces made the dependency reading more likely.

### 5.1 `FRAMEWORK.md` is stale and partially contradicts itself

`FRAMEWORK.md` opens with:

```text
The fork is unchanged.
The model uses existing framework primitives.
```

That was true at an earlier commit. The same file later lists source ingestion as
a module owned by `kg_build_system.distribution.modules.ingest` with a
"completion barrier." A reader gets both "the fork is unchanged" and "the
framework owns a barrier," without learning that the barrier was a project
workaround or how artifact wiring is supposed to replace it.

### 5.2 `FRAMEWORK.md` describes "plan order" and a "completion barrier"

The same file records source ingestion as:

```text
The framework owns IngestSpec, plan order, execution, the relation bundle
and the completion barrier.
```

That wording reinforces a dependency/ordering model. It does not say that
ordering is supposed to be derived from artifact availability, or that a global
barrier is not the desired composition shape.

### 5.3 `build.py` makes the global gate look normal

`biomedical_kg/build.py` contains:

```python
planners.append(DuckDbSourcePlanner(requires=INGEST_DATA_PATTERN))
```

A reader sees a public planner argument called `requires` and reasonably infers
that the framework's intended mechanism is a prerequisite gate. The project code
is the example. If the example encodes an antipattern, the docs must say so.

### 5.4 Project docs describe the semantic model, not composition

`SEMANTIC-MODEL.md`, `RELATION-CATALOGUE.md`, `LAYOUT.md` and
`CATALOGUE-DECISIONS.md` explain entities, relations, policy, projections,
topology and bindings. They do not explain:

- how a planner contributes steps
- how artifact patterns match producers
- what a port/opening is
- what is derived versus declared
- what must remain unchanged when a producer is added

A reader entering from the project learns the domain model thoroughly and the
composition model not at all.

### 5.5 The project exposes examples of derived steps without the rule

`LAYOUT.md` lists planners, projections, topology and bindings as a tree. It
shows the artefacts but not the composition contract. A reader can navigate the
tree without ever seeing an `ArtifactPattern` fan-in.

### 5.6 There is no link from the project to a composition page

The project README points to `SEMANTIC-MODEL.md`, `RELATION-CATALOGUE.md`,
`SEMANTICS.md`, `LAYOUT.md` and `reference/optimuskg/`. It does not point to a
framework page that states the composition invariants. The only route to the
rule is reading the framework source.

### 5.7 Framework docs are feature-oriented

The framework docs describe modules, planners, executors and the target. The
composition rule is implicit in the assembler implementation. The closest
explicit language is "projection dependency cycle," which can reinforce the DAG
reading rather than dispel it.

### 5.8 The public API invites the dependency reading

- `Input` sounds like a prerequisite, not an artifact opening.
- `Input` accepts an exact artifact type and key, so a named-step artefact can be
  used as an ordering edge.
- `assembly_preference` and `rank` sound like scheduling controls.
- There is no public concept called "producer" or "artifact opening" in the
  normal vocabulary.
- `depends_on` existed on the project's `IngestSpec`; even if that field was
  local, it named the wrong model directly.

### 5.9 There is no conformance test to read

No test in the project or framework states the composition invariant as an
executable rule. A test named and shaped like:

```text
adding_a_producer_does_not_change_consumers
```

would have made the rule visible and would have failed the implementation.

### 5.10 The rule lives in private methods

The decisive logic is in private assembler code:

- `_matched_types`
- `_build_inputs`
- `_index_ports`
- `_takes_type`

A developer is told not to study private methods. If the public docs do not
carry the rule, the private implementation becomes the de facto contract.

## 6. What the docs need

The goal is that a developer can answer these without opening a private module:

1. What does a planner contribute?
2. What does a step declare?
3. How does a consumer find a producer?
4. What is derived rather than declared?
5. What must not change when I add a producer?
6. Where does ordering come from?
7. When is an exact artifact input appropriate?
8. What is an antipattern even though it compiles?

### 6.1 Add a "How composition works" page

Place it before planners, projections or module reference.

Minimum diagram:

```text
planner
  └─ step
       inputs:  artifact types / patterns
       outputs: artifact types
            │
            ▼
assembler
  matches patterns to output types
  derives ports/openings and order
            │
            ▼
executor
```

Minimum invariant block:

```text
Steps never name producer steps.
Consumers declare artifact types or patterns, not step identities.
Ordering is derived from artifact availability, output types and rank.
Adding a producer must not require editing a consumer.
An exact step artifact is consumed only when its data is required.
```

### 6.2 Add an "Adding a producer" task guide

Show the expected change surface:

```text
1. add one producer step/spec
2. declare its output artifact type
3. declare its published relations
4. do not edit downstream consumers
```

Show wrong and right input shapes explicitly:

```python
# Wrong: ordering disguised as an input
Input(
    ArtifactPattern.of("ingest", "step", "ctd"),
    Key(("ctd",)),
    "ctd",
)
```

```python
# Right: consume the artifact family
Input(
    ArtifactPattern.of("ingest", "step", "*"),
    Key(("sources",)),
    "sources",
)
```

State the check:

> If adding a producer requires editing a consumer, the composition is wrong.

### 6.3 Put the contract in public docstrings

At minimum:

- `Input`: an artifact opening, not a producer step
- `ArtifactPattern`: matches every compatible producer
- `Step.inputs`: artifact openings resolved by the assembler
- `Step.outputs`: artifact types this step makes available
- `assembly_preference`: eagerness, not dependency
- `rank`: derived order, not a dependency edge

### 6.4 Add design rules and antipatterns

Each rule should include:

- the wrong code shape
- why it compiles anyway
- the artifact-matching replacement
- the change scenario it breaks

Candidate rules:

```text
Do not add depends_on to a producer spec.
Do not use a named-step artifact as a barrier.
Do not use numeric priority to encode data availability.
Do not make consumers enumerate producers.
Do not require renumbering when a producer is added.
```

### 6.5 Add a glossary

Define the vocabulary in one place:

```text
component
planner
step
instruction
artifact type
artifact pattern
output
input
opening
port
feeder
rank
assembly preference
publication
```

### 6.6 Document change scenarios, not only architecture

Add sections for:

- adding a producer
- adding a consumer
- adding an optional producer
- splitting one producer into two
- deferring a step
- changing an artifact type
- adding a phase/component
- removing a producer

For each, state which files should and should not change.

### 6.7 Make conformance tests part of the docs

Link tests that encode the rule:

```text
test_adding_a_producer_does_not_change_consumers
test_pattern_consumer_sees_every_matching_producer
test_exact_artifact_input_does_not_encode_ordering
```

Tests are executable documentation and fail when the principle is violated.

### 6.8 Fix "dependency" language

Define two different meanings:

- data dependency through an artifact
- step ordering through a declared edge

Then state which one the framework supports:

> Data dependencies are expressed by artifact identity. The framework does not
> express step-to-step execution dependencies.

### 6.9 Navigation

The intended route should be:

```text
README
  → How composition works
      → Adding a producer
      → Design rules / antipatterns
      → Glossary
      → Module reference
```

Not:

```text
README
  → module reference
      → planner API
          → private assembler
```

## 7. Specific edits for `optimus-kg-model`

### `FRAMEWORK.md`

- Update the fork reference from `df06520` to the current fork HEAD.
- Remove "The fork is unchanged" or replace it with the actual boundary.
- Replace "plan order, execution, the relation bundle and the completion barrier"
  with artifact-producer language.
- State that `depends_on` and the global `requires` gate are project workarounds,
  not the target composition model.
- Link to the framework composition page.

### `biomedical_kg/build.py`

- Remove `DuckDbSourcePlanner(requires=INGEST_DATA_PATTERN)` once assembled model
  tables are published as the artifact types source steps consume.
- If the gate remains temporarily, comment it as a bridge, not as design.

### Project docs

- Add a short "framework composition" section to `LAYOUT.md` or `README.md`.
- Link from `FRAMEWORK.md` to the framework invariants page.
- Document that adapters are producers, not dependency nodes.

## 8. Open questions for the framework owner

1. Is an exact step artifact input ever legitimate? If so, when?
2. Should named-step artifact inputs be forbidden for ordering, and how?
3. Is `ingest` a phase or simply a producer group with a barrier artifact?
4. Should `IngestSpec.depends_on` be removed entirely?
5. How should optional or skipped producers be represented?
6. How should assembled model tables be published as artifacts that source steps
   consume, replacing the global `requires` gate?
7. What is the public term for "producer" — `Step`, `Planner`, or something else?
8. Should `assembly_preference` and `rank` be documented as non-semantic?

## 9. One-sentence summary

The composition principle was implicit in private assembler code and absent from
the project's entry surfaces, so a plausible task-DAG reading of the public API
compiled, passed tests, and produced the wrong ingestion abstraction.

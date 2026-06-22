# IMPLEMENTATION_GUIDELINES

## Status

Permanent engineering constitution for Curriculum Factory implementation.

This document governs how code is written, organized, reviewed, tested, and extended after the architecture freeze.

If any implementation decision conflicts with the frozen architecture, the architecture wins.

## Frozen Architectural Sources

All implementation must faithfully realize the following frozen specifications:

- Product Definition
- Lesson Brief API
- Intelligence Boundary
- Responsibility Matrix
- Generation Workflow
- Context Architecture
- ADR-001 Least Context Principle
- ADR-002 Immutable Context Principle
- ADR-003 Context Before Prompt

No code contribution may redesign these specifications unless a future ADR explicitly approves the change.

## Rule 1: One Milestone = One Pull Request

**Principle**

Each milestone must remain independently reviewable, testable, and mergeable.

**Rationale**

Small architectural steps are easier to validate, safer to merge, and simpler to debug.

**Required Behaviour**

- Implement exactly one milestone per pull request.
- Keep the change set narrow enough that a reviewer can identify the architectural owner quickly.
- Ensure the milestone can run in isolation from future milestones.

**Forbidden Behaviour**

- Combining multiple milestones into one pull request.
- Hiding unfinished milestone work behind unrelated changes.
- Merging partial work that depends on a future milestone to become executable.

**Examples**

- Good: `Milestone 2 - Lesson Brief Parser and Validator`
- Bad: `Parser + Context Loader + Prompt Builder + Generator`

## Rule 2: One Module = One Responsibility

**Principle**

Every Python module must correspond to exactly one architectural responsibility.

**Rationale**

Responsibility boundaries are the foundation of maintainable code and predictable ownership.

**Required Behaviour**

- Keep parsing, loading, generation, materialization, and validation in separate modules.
- Name modules according to their architectural role.
- Make ownership obvious from the module boundary.

**Forbidden Behaviour**

- Mixing CLI logic with parsing logic.
- Mixing prompt assembly with context loading.
- Mixing validation with generation inside the same module.

**Examples**

- Good: `lesson_brief_parser.py` only parses.
- Bad: `workflow_utils.py` parses, loads context, builds prompts, and validates output.

## Rule 3: No Business Logic Inside CLI

**Principle**

The CLI is an adapter, not an application layer.

**Rationale**

Workflow logic embedded in the CLI becomes hard to test, hard to reuse, and hard to evolve.

**Required Behaviour**

- CLI may only read input, call the application layer, and display results.
- CLI must delegate all workflow and business decisions to application code.
- CLI errors must reflect application outcomes rather than implement custom workflow branches.

**Forbidden Behaviour**

- Deciding workflow order inside CLI commands.
- Loading course knowledge directly from CLI code.
- Building prompts or mutating runtime objects inside CLI code.

**Examples**

- Good: CLI calls `run_generation(lesson_brief)`.
- Bad: CLI parses fields, loads contexts, assembles prompt, calls model, and writes files inline.

## Rule 4: Architecture First

**Principle**

Every public class, function, and module must map directly to one frozen architectural responsibility.

**Rationale**

Unowned components create drift between code and architecture.

**Required Behaviour**

- Identify the architectural owner of every public component.
- State ownership clearly in reviews, tests, and documentation where relevant.
- Reject any component that cannot name its owner.

**Forbidden Behaviour**

- Introducing helper abstractions with no architectural owner.
- Creating generic workflow objects that span multiple owners without explicit justification.
- Letting convenience override ownership clarity.

## Rule 5: Explicit Context Only

**Principle**

All runtime context must be explicit.

**Rationale**

Hidden state breaks determinism, portability, and testability.

**Required Behaviour**

- Pass required context objects explicitly into every stage.
- Make context inputs visible in function signatures and runtime contracts.
- Treat context access as a whitelist, not a convenience.

**Forbidden Behaviour**

- Hidden global state.
- Singleton runtime context.
- Implicit environment-driven workflow behaviour.
- Silent fallback to undeclared runtime variables.

**Examples**

- Good: `build_prompt(lesson_spec, course_context, worksheet_skeleton)`
- Bad: `build_prompt()` reading global state from a process-wide context store

## Rule 6: Immutable Runtime Objects

**Principle**

Follow ADR-002. Once a runtime object has been produced and validated, it becomes immutable.

**Rationale**

Mutation hides causality, breaks reproducibility, and makes failures hard to trace.

**Required Behaviour**

- Each stage must produce a new runtime object.
- Validated objects must never be modified in place.
- New versions must be created explicitly when output changes.

**Forbidden Behaviour**

- Editing a previous stage object after validation.
- Reusing a mutable object across multiple stages.
- Silently enriching or repairing context objects downstream.

**Examples**

- Good: `generation_blueprint_v2`
- Bad: mutating `generation_blueprint` in place during validation

## Rule 7: Context Before Prompt

**Principle**

Follow ADR-003. Prompt builders assemble validated context; they do not invent system knowledge.

**Rationale**

The platform's intellectual asset is context, not prompt cleverness.

**Required Behaviour**

- Build prompts only from validated context objects.
- Ensure prompt content is derived from explicit runtime inputs.
- Treat prompts as orchestration artifacts, not knowledge stores.

**Forbidden Behaviour**

- Hiding course facts only inside prompt strings.
- Reconstructing missing context inside prompt builders.
- Letting prompt text redefine architecture or policy.

## Rule 8: No Prompt Hardcoding

**Principle**

Prompt text must be assembled from structured components.

**Rationale**

Scattered prompt strings are unreviewable, untestable, and difficult to change safely.

**Required Behaviour**

- Keep prompt construction centralized.
- Represent prompt inputs as structured data before rendering prompt text.
- Ensure prompt changes remain reviewable as a single architectural concern.

**Forbidden Behaviour**

- Embedding prompt fragments across unrelated modules.
- Hardcoding policy text inside generator clients.
- Duplicating prompt wording in tests, CLI, and runtime code.

## Rule 9: Every Milestone Must Be Executable

**Principle**

After every milestone, the system must still run.

**Rationale**

A milestone that cannot execute cannot be validated as a real architectural step.

**Required Behaviour**

- Keep the end-to-end workflow executable after each milestone.
- Use stubs or mocks when necessary to preserve a runnable path.
- Make incomplete functionality fail clearly rather than fail implicitly.

**Forbidden Behaviour**

- Landing code that breaks existing execution.
- Requiring future milestones before current code can run.
- Leaving dead interfaces with no executable path.

## Rule 10: No Future Engineering

**Principle**

Build only what Version 0.1 needs.

**Rationale**

Speculative infrastructure slows delivery and hides the real shape of the product.

**Required Behaviour**

- Implement only the components required to generate the first real worksheet.
- Prefer simple, local, explicit designs over extensibility frameworks.
- Delay abstractions until a real Version 0.1 need justifies them.

**Forbidden Behaviour**

- Multi-model routing.
- Distributed execution.
- Cloud orchestration.
- Plugin systems.
- Preference memory.
- Database abstraction layers.
- Workflow engines.
- Event buses.

## Rule 11: Milestone Ownership Must Be Singular

**Principle**

Each implementation milestone must map to exactly one architectural owner from the Responsibility Matrix.

**Rationale**

Singular ownership keeps milestones reviewable and prevents hidden cross-layer coupling.

**Required Behaviour**

- Define the owner of each milestone before implementation starts.
- Keep the milestone scope inside that owner's boundary.
- Require explicit architectural justification for any cross-owner milestone.

**Forbidden Behaviour**

- Milestones that span multiple owners by convenience.
- Ownership that changes halfway through a milestone.
- Using one milestone to establish implicit contracts for unrelated owners.

**Examples**

- `Lesson Brief Parser` -> `Lesson Brief`
- `Course Context Loader` -> `Course Knowledge`
- `Prompt Builder` -> `Curriculum Factory Skill`
- `Generator` -> `AI Generation`
- `Materializer` -> `Worksheet Framework`
- `Validator` -> `Curriculum Factory Skill`

## Rule 12: Directional Dependencies Only

**Principle**

Dependency direction must preserve architectural layering.

**Rationale**

Circular and upward dependencies destroy ownership clarity and make the codebase brittle.

**Required Behaviour**

- Prevent circular dependencies.
- Keep lower layers free from upper-layer imports.
- Ensure runtime contracts are imported as stable dependencies, not redefined ad hoc.

**Forbidden Behaviour**

- Circular imports.
- Lower layers importing CLI code.
- Framework code importing generator code.
- Course knowledge modules importing application orchestration logic.

## Rule 13: Prompt Templates Are Data

**Principle**

Prompt templates are data assets, not executable business logic.

**Rationale**

Treating templates as logic blurs ownership and makes prompt changes unsafe.

**Required Behaviour**

- Keep prompt content separate from orchestration decisions.
- Make prompt templates inspectable and reviewable as prompt assets.
- Let application code decide when and how templates are assembled.

**Forbidden Behaviour**

- Encoding workflow branches inside prompt assets.
- Hiding runtime decisions in template logic.
- Duplicating business rules in both prompt assets and application code.

## Testing Philosophy

Implementation follows milestone-driven testing.

Every milestone must be:

- independently executable
- independently testable
- independently reviewable

Permanent testing rules:

- Write or update milestone tests before implementing the milestone.
- Prefer small focused tests over large integration tests.
- Test one responsibility at a time.
- Add integration tests only when the milestone creates a new executable workflow boundary.
- Keep test inputs explicit and deterministic.
- Reject tests that depend on hidden global state or execution order.

Testing priorities:

1. Contract tests for runtime objects and public interfaces
2. Focused unit tests for single-responsibility modules
3. Narrow integration tests for milestone execution paths

## Repository Structure Rules

These rules define the permanent package organization constraints.

**Rule Name**

Repository Boundaries

**Principle**

Repository structure must reflect frozen architectural ownership.

**Rationale**

Code organization is part of the architecture. Poor structure causes ownership drift.

**Required Behaviour**

- Keep runtime objects in `contracts/`.
- Keep business orchestration in `app/`.
- Keep CLI code as a thin entrypoint layer.
- Keep prompt templates as data, not executable logic.
- Organize code by architectural responsibility, not by convenience.

**Forbidden Behaviour**

- Circular dependencies between packages.
- Lower layers importing upper layers.
- CLI importing deep internal modules directly when the application layer can serve as the boundary.
- Duplicating runtime contracts across packages.

**Examples**

- Good: CLI -> application layer -> owned modules
- Bad: CLI -> parser -> context loader -> generator -> template writer through direct internal wiring

## Definition of Done

A milestone is complete only if all of the following are true:

- All tests pass.
- Public interfaces are documented.
- Architecture ownership is clear.
- No forbidden dependencies were introduced.
- No duplicated logic was created.
- CLI remains executable.
- Existing milestones continue to work.

Additional completion checks:

- The milestone remains independently reviewable.
- The milestone remains independently mergeable.
- The milestone does not introduce speculative abstractions.
- Runtime objects preserve explicit context and immutability rules.

## Code Review Contract

Every code review must verify:

- the milestone owner
- the module responsibility boundary
- context visibility boundaries
- immutability compliance
- dependency direction
- milestone executability
- absence of speculative infrastructure

A change that violates this contract must not merge.

## Change Control

These implementation rules are permanent unless explicitly replaced by a future approved architecture decision.

No contributor may bypass this document on the grounds of convenience, speed, or local preference.

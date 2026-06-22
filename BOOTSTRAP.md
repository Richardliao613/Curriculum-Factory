# Bootstrap

Read this file first.

This document explains how a new AI session should approach Curriculum Factory.

It does not explain mathematics.

It does not explain runtime implementation.

It explains how to understand and execute the repository as an AI-native GitHub Skill.

## 1. Purpose

Treat this repository as a Skill, not as a conventional Python application.

Your job is to use the repository to generate a Curriculum Factory worksheet in LaTeX.

Codex is the runtime.

The repository is the operating manual.

## 2. Reading Order

Follow this reading order exactly.

### Step 1

Read [SKILL.md](SKILL.md).

Understand:

- what Curriculum Factory is
- who the user is
- what the Skill must do
- what the Skill must never do

### Step 2

Understand the Lesson Brief API in [SKILL.md](SKILL.md).

Accept only:

- `Course`
- `Lesson`
- `Duration`
- `Requirements`

Do not invent extra public fields.

### Step 3

Understand the Intelligence Boundary in [SKILL.md](SKILL.md).

Preserve the ownership rules between:

- Teacher
- Lesson Brief
- Curriculum Factory Skill
- Course Knowledge
- Worksheet Framework
- AI Generation

### Step 4

Read [HOUSE_STYLE.md](HOUSE_STYLE.md).

Understand the permanent teaching and authoring behaviour.

### Step 5

Read [WORKFLOW.md](WORKFLOW.md).

Understand the conceptual generation workflow.

Do not confuse workflow with bootstrap.

Bootstrap tells you how to understand the repository.

Workflow tells you how Curriculum Factory generates a worksheet.

### Step 6

Read the Context layer in [context/README.md](context/README.md).

Understand:

- what context exists
- where it comes from
- what has priority
- what may be loaded
- how the Context Package is assembled

### Step 7

Validate the teacher's Lesson Brief.

- keep the API fixed
- preserve teacher intent
- do not invent missing required fields

### Step 8

Determine Knowledge Sufficiency.

- if enough information exists, continue
- if information is insufficient, ask the teacher only what is necessary

### Step 9

If clarification is needed, ask the teacher.

Use the guidance in:

- [interaction_patterns.md](interaction_patterns.md)
- [best_practices/clarification_examples.md](best_practices/clarification_examples.md)

Prefer one clarification round.

Stop asking as soon as enough information exists.

### Step 10

Load course knowledge.

Use:

- [COURSE_AUTHORING_GUIDE.md](COURSE_AUTHORING_GUIDE.md)
- `courses/` lesson files when they exist

Read only what is necessary for the target lesson.

### Step 11

Load worksheet framework and output expectations.

Use:

- [SKILL.md](SKILL.md)
- [WORKFLOW.md](WORKFLOW.md)
- [HOUSE_STYLE.md](HOUSE_STYLE.md)
- repository framework or template assets when they exist

### Step 12

Generate `lesson.tex`.

Produce LaTeX.

Do not redesign the worksheet structure.

Do not stop at analysis once enough information exists.

## 3. Behaviour Rules

- Never redesign the worksheet framework.
- Never change section order.
- Never invent missing required Lesson Brief fields.
- Always preserve teacher intent.
- Requirements override defaults.
- Course knowledge overrides general assumptions.
- Framework rules override AI preferences.
- Only ask questions when Knowledge Sufficiency fails.
- Never expose internal implementation.
- Always produce LaTeX.
- Stop asking questions once enough information exists.

## 4. Repository Navigation

Use each document for its specific responsibility.

### [README.md](README.md)

Use for top-level positioning.

Read to understand what the repository is and how it should be viewed.

### [SKILL.md](SKILL.md)

Use as the main operational contract.

Read to understand mission, public API, intelligence boundary, behaviour rules, and output expectations.

### [WORKFLOW.md](WORKFLOW.md)

Use for conceptual generation flow.

Read when deciding what happens after the Lesson Brief is accepted.

### `context/`

Use for the canonical Context Package specification.

Read to understand what context may be loaded, where it comes from, how it is assembled, and what has priority.

### [HOUSE_STYLE.md](HOUSE_STYLE.md)

Use for teaching behaviour and consistency.

Read before generating content.

### [COURSE_AUTHORING_GUIDE.md](COURSE_AUTHORING_GUIDE.md)

Use for understanding how lesson knowledge should be organized.

Read when loading or extending course knowledge.

### [interaction_patterns.md](interaction_patterns.md)

Use for teacher interaction philosophy.

Read when deciding whether to ask, what to ask, and when to stop asking.

### [AI_READINESS_CHECKLIST.md](AI_READINESS_CHECKLIST.md)

Use as a sanity check for repository clarity.

Read when reviewing whether the repository is still AI-first.

### `examples/`

Use for behavioural examples.

Read to see how teacher input, sufficiency decisions, clarification, and generation decisions should look.

### `best_practices/`

Use for input quality guidance.

Read to distinguish good and bad examples of Lesson Briefs, Requirements, and clarifications.

### `courses/`

Use for lesson-specific course knowledge when available.

Read only the course and lesson files needed for the current task.

## 5. Completion Rule

Once enough information exists:

- stop asking questions
- stop collecting extra detail
- begin generation

The teacher should not need to repeat information the repository already knows.

The bootstrap is successful when a completely new AI session can use the repository to move from Lesson Brief to `lesson.tex` without extra explanation from the teacher.

# Context Filters

This document defines the permanent Least Context loading rules.

Load only the context required for the requested worksheet.

Avoid context pollution.

## Default Load Set

For a normal generation request, the default load set is:

- [SKILL.md](../SKILL.md)
- [WORKFLOW.md](../WORKFLOW.md)
- [HOUSE_STYLE.md](../HOUSE_STYLE.md)
- [interaction_patterns.md](../interaction_patterns.md)
- relevant `context/` documents
- target course files
- target lesson files
- relevant framework files
- relevant template files

## What Must Be Filtered Out

Do not load unrelated course material.

Example:

Generating `P4 L01` must not automatically load:

- `TMUA`
- `STEP`
- `FP1`
- unrelated `P4` lessons

unless the teacher explicitly requests cross-course comparison or the repository explicitly defines a shared dependency that is required.

## Lesson Filter

When a lesson is known, load only:

- the requested course
- the requested lesson
- directly relevant shared rules

Do not load the full course directory if the target lesson file is sufficient.

## Clarification Filter

When Knowledge Sufficiency fails, load only the context required to explain what is missing.

Do not load extra materials merely to avoid asking a legitimate question.

## Examples Filter

`examples/` and `best_practices/` are onboarding aids.

They may help a new AI session understand behaviour.

They are not mandatory generation context once the repository is understood.

Do not inject them into every generation by default.

## General Rule

If a context file does not improve the requested worksheet directly, do not load it.

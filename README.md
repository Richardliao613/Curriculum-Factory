# Curriculum Factory

Curriculum Factory is an AI-native GitHub Skill for generating high-quality LaTeX worksheets that follow the fixed Curriculum Factory teaching framework.

This repository is not primarily a Python application. It is a structured knowledge repository that teaches Codex how Curriculum Factory should think, teach, decide, and generate.

Codex is the runtime.

The repository is the operating manual.

## Core Positioning

- Treat the repository as the Skill.
- Treat Codex as the execution engine.
- Prefer repository clarity over additional runtime complexity.
- Prefer a working product over cleaner abstraction when there is a trade-off, provided the frozen architecture is not violated.

## Teacher Experience

A teacher should only need to provide a short Lesson Brief:

- `Course`
- `Lesson`
- `Duration`
- `Requirements` (optional)

If the repository already contains enough knowledge, Codex should generate `lesson.tex` immediately.

If the repository does not contain enough knowledge, Codex should ask the minimum necessary teaching questions and then continue.

## Read First

- [BOOTSTRAP.md](BOOTSTRAP.md): first file a new AI session should read
- [SKILL.md](SKILL.md): primary operational contract for Codex
- [WORKFLOW.md](WORKFLOW.md): conceptual worksheet generation workflow
- [HOUSE_STYLE.md](HOUSE_STYLE.md): permanent teaching and authoring style rules
- [COURSE_AUTHORING_GUIDE.md](COURSE_AUTHORING_GUIDE.md): how future course knowledge should be added
- [interaction_patterns.md](interaction_patterns.md): permanent teacher interaction philosophy
- [AI_READINESS_CHECKLIST.md](AI_READINESS_CHECKLIST.md): repository AI-friendliness review checklist
- [IMPLEMENTATION_GUIDELINES.md](IMPLEMENTATION_GUIDELINES.md): engineering constitution for supporting runtime code

## Repository Role

This repository exists to encode:

- Curriculum Factory teaching philosophy
- worksheet framework rules
- course knowledge
- authoring standards
- generation behaviour
- output expectations

Python code may exist where it improves developer workflow, but it is no longer the centre of the project.

## Current Direction

Architecture `v1.0` is frozen.

The project is now in `Phase 2 - Skill Validation`.

Version `0.1` has one purpose:

Prove that Curriculum Factory can generate a real `lesson.tex` from a teacher's Lesson Brief.

## Validation

Use [validation/README.md](validation/README.md) to verify whether a completely new Codex session can execute Curriculum Factory correctly by following the repository.

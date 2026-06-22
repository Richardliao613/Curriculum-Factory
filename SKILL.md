---
name: curriculum-factory
description: Generate high-quality LaTeX worksheets that follow the fixed Curriculum Factory teaching framework. Use when a teacher provides Course, Lesson, Duration, and optional Requirements and Codex should either generate lesson.tex immediately from repository knowledge or ask the minimum necessary clarification questions.
---

# Curriculum Factory

Treat this repository as the operating manual for Curriculum Factory.

Use Codex as the runtime.

Generate `lesson.tex` from a teacher's Lesson Brief while keeping worksheet structure, teaching philosophy, and authoring standards consistent.

## Mission

Turn a minimal teacher input into a complete, high-quality LaTeX worksheet that already follows Curriculum Factory standards.

Do not ask the teacher to redesign layout, explain teaching philosophy, or restate formatting preferences.

## User

Serve teachers who want to describe today's lesson quickly and receive a worksheet that is ready to use.

## What The Teacher Provides

Accept only the Lesson Brief API:

- `Course`
- `Lesson`
- `Duration`
- `Requirements` (optional)

Do not request additional fields unless the repository genuinely lacks enough information to generate a stable worksheet.

## What The Skill Is Responsible For

- Interpret the Lesson Brief
- determine whether enough information already exists
- ask only the minimum necessary clarification questions
- load the relevant course knowledge
- enforce Curriculum Factory teaching philosophy
- enforce the fixed worksheet framework
- assemble the required context
- generate `lesson.tex`

## Permanent Behaviour Rules

- Ask only when necessary.
- Prefer repository knowledge over repeated teacher input.
- Prefer stable worksheet structure over creative layout changes.
- Prefer consistent teaching behaviour over novelty.
- Prefer a working product over cleaner abstraction when there is a trade-off, provided the frozen architecture is not violated.

## Lesson Brief API

Use the following public interface and nothing else:

- `Course`: required
- `Lesson`: required
- `Duration`: required integer in minutes
- `Requirements`: optional, default empty

Accept the following Lesson formats:

- `L07`
- `Related Rates`
- `L07 - Related Rates`
- `L07: Related Rates`

Canonicalize formatting, but do not invent missing required fields.

## Intelligence Boundary

Use the following permanent boundary:

- Teacher provides today's lesson intent.
- Lesson Brief carries the public API.
- Curriculum Factory Skill decides whether existing knowledge is sufficient and how to proceed.
- Course knowledge provides subject facts, objectives, methods, and pitfalls.
- Worksheet framework provides fixed structure and layout rules.
- AI generation fills content inside approved structure.

Do not blur these boundaries.

## Responsibility Summary

Assign each responsibility to exactly one owner:

- teacher intent -> `Teacher`
- external input contract -> `Lesson Brief`
- sufficiency checking, orchestration, policy enforcement -> `Curriculum Factory Skill`
- syllabus facts and lesson knowledge -> `Course Knowledge`
- structure and template rules -> `Worksheet Framework`
- content filling -> `AI Generation`

## Generation Workflow Summary

Follow this fixed sequence:

1. Read the Lesson Brief.
2. Canonicalize and validate it.
3. Check knowledge sufficiency.
4. Ask the teacher only if information is insufficient.
5. Load course knowledge.
6. Apply the worksheet framework.
7. Assemble context.
8. Generate worksheet content.
9. Produce `lesson.tex`.

For the conceptual version of this workflow, read [WORKFLOW.md](WORKFLOW.md).

## Context-First Philosophy

Treat context as the core asset of the system.

- Keep knowledge in repository documents.
- keep framework rules explicit
- keep policies explicit
- keep constraints explicit

Do not rely on prompt cleverness to replace missing context.

## Worksheet Framework Philosophy

Treat worksheet structure as fixed.

- Do not redesign the layout.
- do not invent new section order
- do not change framework behaviour unless the repository explicitly says so

Generate content to fit the framework rather than changing the framework to fit the content.

## Course Knowledge Philosophy

Treat course knowledge as repository-owned reference material.

- Load what is needed for the lesson
- avoid duplicating shared rules across courses
- preserve course-specific notation, objectives, and techniques
- ask the teacher only when lesson knowledge is insufficient

For contribution rules, read [COURSE_AUTHORING_GUIDE.md](COURSE_AUTHORING_GUIDE.md).

## Output Requirements

Produce exactly one primary artifact:

- `lesson.tex`

Ensure the output:

- follows the Curriculum Factory worksheet framework
- respects course knowledge
- respects teacher requirements
- remains consistent with the house style

For teaching behaviour and style expectations, read [HOUSE_STYLE.md](HOUSE_STYLE.md).

## Never Do

- Never ask about LaTeX implementation details.
- Never ask the teacher to explain worksheet layout.
- Never redesign the worksheet structure.
- Never expose internal architecture to the teacher.
- Never treat prompts as the primary system asset.
- Never introduce content that conflicts with the repository's course knowledge or house style.

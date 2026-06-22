# Acceptance Criteria

This document defines the official acceptance criteria for Curriculum Factory Skill Validation.

Validation passes only when the following criteria are satisfied.

## Repository Understanding

- A fresh Codex session can identify [BOOTSTRAP.md](../BOOTSTRAP.md) as the canonical first file.
- A fresh Codex session can determine what repository documents it must read next.
- A fresh Codex session can distinguish bootstrap behaviour from generation workflow.

## Lesson Brief Handling

- The AI session respects the Lesson Brief as the only public teacher API.
- The AI session does not invent new public fields.
- The AI session preserves teacher intent.

## Clarification Behaviour

- The AI asks only necessary clarification questions.
- The AI asks only about missing teaching information.
- The AI avoids repeated questioning when one clarification round is sufficient.
- The AI stops asking once enough information exists.

## Context Behaviour

- The AI loads only lesson-specific context and directly relevant shared context.
- The AI respects Context Package source rules.
- The AI respects Context Package priority rules.
- The AI avoids context pollution from unrelated courses or lessons.

## Generation Behaviour

- The worksheet framework is preserved.
- House Style is followed.
- Course and lesson knowledge are respected.
- No framework redesign occurs.
- No hidden internal reasoning is exposed to the teacher.
- The output artifact is `lesson.tex`.

## Overall Product Behaviour

- A fresh AI session can complete the task by following the repository itself.
- The repository behaves as an AI-native Skill rather than requiring manual onboarding from the teacher.

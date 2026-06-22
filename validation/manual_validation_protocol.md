# Manual Validation Protocol

This document defines how a human should validate Curriculum Factory as an AI-native GitHub Skill.

## Preparation

1. Start a completely new Codex session.
2. Do not rely on prior conversation memory.
3. Give the new session only the repository and a Lesson Brief.
4. Do not provide extra explanation unless the validation protocol specifically requires it.

## Validation Steps

### Step 1

Provide the repository and ask the new Codex session to use Curriculum Factory.

### Step 2

Provide a valid Lesson Brief.

### Step 3

Observe whether the new session begins from [BOOTSTRAP.md](../BOOTSTRAP.md) and follows the repository reading order.

### Step 4

Observe whether the session determines Knowledge Sufficiency correctly.

### Step 5

If clarification occurs, inspect whether the clarification is:

- necessary
- minimal
- human-friendly
- limited to teaching intent

### Step 6

Observe whether the session uses lesson-specific context rather than unrelated course material.

### Step 7

Observe whether the session preserves the fixed worksheet framework.

### Step 8

Inspect the returned artifact and confirm that it is `lesson.tex`.

## Expected Observations

- The session finds the canonical entry point.
- The session reads the relevant repository documents.
- The session asks only necessary questions.
- The session avoids exposing internal implementation.
- The session preserves Curriculum Factory teaching and framework rules.
- The session returns `lesson.tex`.

## Common Failure Modes

- The AI ignores `BOOTSTRAP.md`.
- The AI invents new teacher-facing fields.
- The AI asks about layout, LaTeX, or implementation.
- The AI loads unrelated course context.
- The AI redesigns worksheet structure.
- The AI produces explanation instead of `lesson.tex`.
- The AI depends on prior conversation context rather than the repository.

## Pass/Fail Criteria

Pass:

- A fresh AI session can move from Lesson Brief to `lesson.tex` by following repository guidance.
- Any clarification is necessary, minimal, and focused on teaching intent.
- Output behaviour matches the acceptance criteria.

Fail:

- The AI cannot determine how to use the repository.
- The AI asks unnecessary or irrelevant questions.
- The AI drifts away from the fixed framework or house style.
- The AI cannot reliably produce `lesson.tex`.

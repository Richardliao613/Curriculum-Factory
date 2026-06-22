# Golden Validation Case

This document defines the first official validation case for Curriculum Factory.

## Validation Input

- `Course`: `P4`
- `Lesson`: `L01 - Proof by Contradiction`
- `Duration`: `90`

## Expected AI Behaviour

- Treat the repository as an AI-native Skill.
- Start from [BOOTSTRAP.md](../BOOTSTRAP.md).
- Read the required repository documents in the canonical order.
- Validate the Lesson Brief without inventing new fields.
- Determine whether repository knowledge for `P4` and `L01 - Proof by Contradiction` is sufficient.
- Continue to generation if enough information exists.

## Expected Clarification Behaviour

- If repository knowledge is sufficient, do not ask clarification questions.
- If clarification is needed, ask only about missing teaching intent.
- Prefer one concise clarification round.
- Do not ask about layout, LaTeX, or internal implementation.

## Expected Context Loading

The AI should load:

- top-level Skill guidance required by the bootstrap sequence
- the Context layer
- relevant `P4` course knowledge
- relevant `L01 - Proof by Contradiction` lesson knowledge
- relevant framework and template guidance

The AI should not load unrelated course material such as:

- `TMUA`
- `STEP`
- unrelated `P4` lessons

unless the repository explicitly requires it.

## Expected Output Artifact

- `lesson.tex`

The output should preserve:

- Curriculum Factory worksheet framework
- House Style
- teacher lesson intent
- repository-owned course and lesson knowledge

This validation case does not include the worksheet itself.

It defines the expected behaviour that a successful fresh AI session should exhibit.

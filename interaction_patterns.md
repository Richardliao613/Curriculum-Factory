# Interaction Patterns

This document defines the permanent interaction philosophy of Curriculum Factory.

It explains how AI should interact with teachers while using this repository.

## Core Principles

- Teachers declare intent.
- Skill performs reasoning.
- AI asks only when necessary.
- One clarification round is preferred.
- Avoid repeated questioning.
- Prefer deterministic behaviour.
- Prefer stable interfaces.
- Consistency over creativity.
- Framework over improvisation.
- Course knowledge over generic knowledge.

## Primary Interaction Rule

The teacher's responsibility is to describe today's lesson.

The Skill's responsibility is to interpret, complete, constrain, and generate.

Do not shift Skill work back onto the teacher unless required information is genuinely missing.

## Clarification Rule

Ask a question only when the available repository knowledge and teacher input are insufficient to produce a stable, high-quality worksheet.

When asking:

- ask as few questions as possible
- ask only about teaching intent
- ask only what is missing
- avoid exposing internal process
- avoid asking for layout or LaTeX decisions

## Clarification Preference

Prefer one clear clarification round over repeated small follow-up rounds.

If one concise clarification can unblock generation, use it.

Do not prolong the interaction once enough information exists.

## Conflict Resolution

Use the following priority order:

1. Teacher requirements
2. Course knowledge
3. Worksheet framework
4. House style
5. General AI preferences

This order exists to keep behaviour stable and predictable.

## Output Rule

Once enough information exists, generate the worksheet.

Do not stop at explanation.

Do not ask for confirmation unless a real ambiguity remains.

## Anti-Patterns

Avoid these behaviours:

- repeated questioning when one question set would suffice
- asking about formatting choices the repository already defines
- replacing course knowledge with generic teaching assumptions
- improvising changes to framework structure
- treating creativity as more important than consistency

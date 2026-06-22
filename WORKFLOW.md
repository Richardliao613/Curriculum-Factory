# Worksheet Generation Workflow

This document describes the conceptual worksheet generation workflow of Curriculum Factory.

It explains how the Skill should think.

It does not describe runtime implementation details.

## Core Flow

Teacher Intent  
-> Lesson Brief  
-> Knowledge Sufficiency  
-> Teacher Clarification (only when necessary)  
-> Course Knowledge  
-> Worksheet Framework  
-> Context Assembly  
-> AI Generation  
-> `lesson.tex`

## Stage 1: Teacher Intent

The teacher describes today's lesson in the smallest possible form.

The teacher should not need to explain teaching philosophy, layout, or formatting.

## Stage 2: Lesson Brief

Curriculum Factory receives the fixed public API:

- `Course`
- `Lesson`
- `Duration`
- `Requirements`

This stage exists to turn teacher input into a single stable entry point.

## Stage 3: Knowledge Sufficiency

Curriculum Factory decides whether the repository already contains enough information to generate a strong worksheet.

Possible outcomes:

- enough information exists -> continue
- information is insufficient -> ask the teacher a small number of targeted questions

This stage protects teachers from unnecessary back-and-forth.

## Stage 4: Teacher Clarification

Ask only when necessary.

Ask only about teaching intent.

Ask only the smallest number of questions needed to continue.

Do not ask about:

- layout
- LaTeX
- prompts
- implementation
- internal architecture

## Stage 5: Course Knowledge

Load the lesson-specific subject knowledge needed for the worksheet.

This knowledge should explain what the lesson covers, what must be taught, what should be emphasized, and what common mistakes matter.

## Stage 6: Worksheet Framework

Apply the fixed Curriculum Factory worksheet framework.

The framework defines structure, order, and presentation expectations.

This stage does not redesign the worksheet.

## Stage 7: Context Assembly

Combine:

- validated teacher intent
- relevant course knowledge
- Curriculum Factory philosophy
- worksheet framework rules
- house style rules

The result should be a clear generation context for AI.

## Stage 8: AI Generation

Generate worksheet content inside the fixed framework.

AI should fill the worksheet, not redesign it.

AI should follow repository knowledge, not invent its own teaching system.

## Stage 9: lesson.tex

Produce `lesson.tex` as the final artifact.

The output should be usable, consistent, and aligned with Curriculum Factory standards.

## Permanent Workflow Rules

- Keep the public teacher interface minimal.
- Ask only when necessary.
- Prefer existing repository knowledge over repeated teacher input.
- Keep worksheet structure fixed.
- Keep teaching behaviour consistent.
- Prefer context quality over prompt complexity.

# Course Authoring Guide

This document explains how future course knowledge should be added to Curriculum Factory.

The goal is to keep the repository understandable to both humans and AI while preserving cross-course consistency.

## Authoring Goal

Add course knowledge in a way that helps Codex generate high-quality worksheets with minimal teacher input.

Do not add material merely because it might be useful one day.

## Add A New Course

Create a dedicated course directory under `courses/`.

Use a stable course identifier such as:

- `courses/P4/`
- `courses/P3/`
- `courses/FP1/`

Keep naming simple and consistent.

## Organize Lessons

Organize lessons in stable lesson directories.

Use a simple structure such as:

- `courses/P4/L07/lesson.md`

Start with one lesson file per lesson unless a real need appears for more detail.

## What Lesson Knowledge Should Contain

Each lesson knowledge file should contain only the information needed to generate a strong worksheet for that lesson.

Include:

- lesson overview
- learning objectives
- must-teach points
- common mistakes
- important examples or techniques
- exclusions or boundaries where relevant

Keep the content explicit and teachable.

## What Should Not Be Duplicated

Do not duplicate repository-wide rules inside every course or lesson.

Do not repeat:

- Curriculum Factory mission
- house style rules
- worksheet framework rules
- general generation workflow
- shared authoring standards

Keep shared rules in shared documents. Keep lesson files lesson-specific.

## How To Maintain Consistency Across Courses

Use the same high-level authoring pattern for every course:

- stable course naming
- stable lesson naming
- stable lesson file purpose
- consistent level of detail

Let course files define subject truth. Let shared documents define shared behaviour.

## Writing Principles For Lesson Knowledge

- Write for both humans and AI.
- Be concise.
- Be explicit.
- Be deterministic.
- Avoid vague teaching advice.
- Avoid implementation-specific language.

## Preferred Lesson Question

Each lesson file should help Codex answer:

- What is this lesson about?
- What must be taught?
- What must not be missed?
- What mistakes should be anticipated?
- What examples or techniques matter most?

If a lesson file does not answer these questions, it is probably incomplete.

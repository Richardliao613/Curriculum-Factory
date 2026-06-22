# Context Priority

This document defines the permanent precedence rules for Curriculum Factory context.

## Priority Order

Use this order when two context sources appear to conflict:

1. Valid explicit teacher requirements
2. Valid clarified teacher intent
3. Lesson Context
4. Course Context
5. Worksheet Framework
6. House Style
7. Generation Policies
8. General AI knowledge

## Why This Order Exists

### Teacher Requirements First

Curriculum Factory exists to serve the teacher's lesson intent.

If a teacher gives a valid explicit requirement, that requirement should override defaults.

### Clarified Teacher Intent Second

When clarification has been requested legitimately, the teacher's answer becomes part of the authoritative lesson request.

### Lesson Context Before Course Context

Lesson-specific truth is more precise than course-wide truth.

If the lesson file says what must be taught today, that should outweigh general course assumptions.

### Course Context Before Framework

Course knowledge determines subject truth.

Framework controls structure, not mathematics.

### Framework Before House Style

Framework defines immutable worksheet organization.

House Style influences instructional behaviour inside the framework, not the framework itself.

### House Style Before Generation Policies

House Style controls the teaching feel of the output.

Generation Policies control behaviour and decision rules around generation.

### General AI Knowledge Last

General model knowledge is the weakest source.

It may help only when it does not conflict with repository-owned context.

## Scope Rule

Priority does not allow a lower-scope instruction to break a higher-scope boundary.

Example:

- a teacher may ask to leave homework blank
- a teacher may not implicitly authorize framework redesign

Use priority rules only within valid architectural scope.

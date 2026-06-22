# Context Contract

This document defines the canonical Context Package of Curriculum Factory.

Every worksheet generation must receive a complete Context Package before any prompt is built.

## Canonical Context Package

The Context Package consists of these mandatory components:

1. `Teacher Intent`
2. `Requirements`
3. `Course Context`
4. `Lesson Context`
5. `Worksheet Framework`
6. `House Style`
7. `Generation Policies`
8. `Template Metadata`

## Component Definitions

### 1. Teacher Intent

Represents the teacher's declared lesson request.

It includes:

- `Course`
- `Lesson`
- `Duration`
- any valid clarification answers that further define today's lesson

This component defines what the teacher wants taught today.

### 2. Requirements

Represents explicit teacher overrides and constraints.

Examples:

- leave homework blank
- three worked examples
- minimalist worksheet

This component modifies defaults but does not authorize framework redesign.

### 3. Course Context

Represents course-level subject truth.

It includes information such as:

- course scope
- notation expectations
- course-wide methods
- exam style assumptions

This component defines what is normal for the target course.

### 4. Lesson Context

Represents lesson-specific teaching content.

It includes information such as:

- lesson overview
- learning objectives
- must-teach content
- common mistakes
- important examples or techniques
- exclusions or boundaries

This component defines what matters for the target lesson.

### 5. Worksheet Framework

Represents the fixed Curriculum Factory worksheet structure.

It includes:

- section structure
- section order
- immutable framework behaviour
- output shape expectations

This component defines how the worksheet must be organized.

### 6. House Style

Represents the permanent teaching and authoring style.

It includes:

- tone
- mathematical language
- example style
- practice style
- homework philosophy
- minimalist philosophy
- consistency rules

This component defines how the worksheet should behave instructionally.

### 7. Generation Policies

Represents permanent behaviour rules that govern generation decisions.

It includes policies such as:

- ask only when necessary
- preserve teacher intent
- framework over improvisation
- context before prompt

This component defines how Curriculum Factory should think before generation.

### 8. Template Metadata

Represents the fixed output target that generation is filling.

It includes:

- output artifact type
- template identity
- expected output format
- any fixed template constraints needed before prompt building

This component defines what the generated worksheet must ultimately fit.

## Completion Rule

A Context Package is complete only when all eight components are present.

If a component is missing, generation should not begin.

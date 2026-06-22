# Context Sources

This document defines where each Context Package component comes from.

## Source Map

### Teacher Intent

Source:

- Lesson Brief
- teacher clarification answers, if clarification was required

### Requirements

Source:

- Lesson Brief
- teacher clarification answers, only when they explicitly add or refine requirements

### Course Context

Source:

- `courses/`
- course-level reference files when they exist

### Lesson Context

Source:

- target lesson files in `courses/`
- lesson-specific knowledge files such as `courses/<Course>/<Lesson>/lesson.md`

### Worksheet Framework

Source:

- `framework/`
- fixed framework guidance in repository documents

### House Style

Source:

- [HOUSE_STYLE.md](../HOUSE_STYLE.md)

### Generation Policies

Source:

- [SKILL.md](../SKILL.md)
- [WORKFLOW.md](../WORKFLOW.md)
- [interaction_patterns.md](../interaction_patterns.md)
- `context/` specifications

### Template Metadata

Source:

- `templates/`
- framework-owned template notes when they exist

## Source Rule

Each context component must be assembled from its declared source.

If the required source does not exist or does not contain enough information, Knowledge Sufficiency fails and the teacher may be asked a targeted clarification question.

Do not replace missing repository knowledge with hidden assumptions.

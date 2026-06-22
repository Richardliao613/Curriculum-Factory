# End-to-End Validation

This document defines the canonical validation workflow for Curriculum Factory.

It verifies that a brand-new Codex session can execute the Skill correctly by following the repository.

## Validation Flow

Teacher  
-> Provides Lesson Brief  
-> New Codex Session  
-> Reads [BOOTSTRAP.md](../BOOTSTRAP.md)  
-> Reads required repository documents  
-> Determines Knowledge Sufficiency  
-> Requests clarification only if necessary  
-> Assembles Context Package  
-> Builds Prompt  
-> Generates `lesson.tex`  
-> Self-checks against House Style  
-> Returns `lesson.tex`

## Stage 1: Teacher Provides Lesson Brief

The teacher provides the fixed public API:

- `Course`
- `Lesson`
- `Duration`
- `Requirements`

The teacher should not need to explain repository structure or internal behaviour.

## Stage 2: New Codex Session

Validation must assume a fresh AI session with:

- no prior conversation history
- no prior memory of the repository
- access only to the repository itself

This stage exists to validate true repository-driven behaviour.

## Stage 3: Read BOOTSTRAP.md

The new AI session must begin with [BOOTSTRAP.md](../BOOTSTRAP.md).

It should learn:

- what the repository is
- what to read next
- how to approach generation
- when to ask questions
- when to stop asking questions

## Stage 4: Read Required Repository Documents

The AI session should read only the documents required by the bootstrap order and the requested lesson.

This includes:

- [SKILL.md](../SKILL.md)
- [WORKFLOW.md](../WORKFLOW.md)
- [HOUSE_STYLE.md](../HOUSE_STYLE.md)
- `context/`
- lesson-specific course knowledge
- relevant framework and template documents

It should avoid unrelated context.

## Stage 5: Determine Knowledge Sufficiency

The AI session must decide whether enough information already exists to continue.

Outcomes:

- enough information exists -> continue
- information is insufficient -> ask the teacher targeted clarification

## Stage 6: Request Clarification Only If Necessary

If clarification is needed, the AI session should:

- ask only about missing teaching intent
- ask as few questions as possible
- prefer one clarification round
- avoid layout or implementation questions

If enough information already exists, no clarification should occur.

## Stage 7: Assemble Context Package

The AI session should assemble the full Context Package using the rules in `context/`.

The Context Package must include all mandatory context components and respect:

- source rules
- priority rules
- least-context loading rules

## Stage 8: Build Prompt

Only after context assembly may the AI session build a prompt.

The prompt should be derived from the Context Package.

The prompt should not become a substitute for missing repository context.

## Stage 9: Generate lesson.tex

The AI session should generate `lesson.tex`.

The worksheet must follow the fixed Curriculum Factory framework.

The AI session must generate content, not redesign the structure.

## Stage 10: Self-Check Against House Style

Before returning the output, the AI session should check that the worksheet:

- preserves teacher intent
- respects course and lesson knowledge
- follows the fixed framework
- aligns with [HOUSE_STYLE.md](../HOUSE_STYLE.md)

## Stage 11: Return lesson.tex

The final returned artifact should be `lesson.tex`.

The validation succeeds only when a fresh AI session can complete this flow without hidden guidance from prior conversation context.

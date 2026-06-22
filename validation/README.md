# Validation

This directory defines how Curriculum Factory should be validated as an AI-native GitHub Skill.

Validation is not the same thing as software testing.

Software testing checks whether code behaves correctly.

Validation checks whether a completely new AI session can read the repository, understand the Skill, and correctly execute it.

Treat validation as product proof.

The repository is the product.

The AI is the runtime.

The question is not only "Does the code run?"

The real question is "Can a fresh Codex session use this repository to generate a correct `lesson.tex`?"

Read these files in order:

1. [end_to_end_validation.md](end_to_end_validation.md)
2. [acceptance_criteria.md](acceptance_criteria.md)
3. [manual_validation_protocol.md](manual_validation_protocol.md)
4. [golden_validation_case.md](golden_validation_case.md)

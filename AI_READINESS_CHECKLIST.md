# AI Readiness Checklist

Use this checklist to verify that Curriculum Factory remains understandable to a completely new AI session.

## Entry Point

- [ ] Is there a single canonical first file to read?
- [ ] Does [BOOTSTRAP.md](BOOTSTRAP.md) clearly explain how an AI should approach the repository?
- [ ] Does [README.md](README.md) position the repository as an AI-native Skill?

## Public Interface

- [ ] Is the Lesson Brief still the only public teacher API?
- [ ] Are the four public fields still explicit and unchanged?
- [ ] Can a new AI session validate the Lesson Brief without hidden assumptions?

## Ownership And Boundaries

- [ ] Are responsibilities still clearly separated?
- [ ] Is the Intelligence Boundary still stable?
- [ ] Can an AI determine what belongs to Teacher, Skill, Course Knowledge, Framework, and AI Generation?

## Behaviour

- [ ] Can Codex determine when to ask questions?
- [ ] Does the repository clearly say when to stop asking?
- [ ] Are interaction rules deterministic rather than vague?

## Knowledge And Framework

- [ ] Can Codex find course knowledge when it exists?
- [ ] Is worksheet framework behaviour clearly constrained?
- [ ] Is the framework treated as immutable during generation?

## Examples And Guidance

- [ ] Are behavioural examples available in `examples/`?
- [ ] Are best-practice examples available in `best_practices/`?
- [ ] Can both humans and AI distinguish good from bad inputs?

## AI-First Quality

- [ ] Does the repository remain understandable without conversation memory?
- [ ] Can a new AI session use the repository without extra explanation from the teacher?
- [ ] Does the repository remain AI-first rather than runtime-first?

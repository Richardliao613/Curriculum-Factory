# Context Layer

This directory defines the canonical Context Package for Curriculum Factory.

Curriculum Factory is a context-driven system.

Prompts are transient.

Context is the contract.

Use this directory to answer six questions:

- what context exists
- where context comes from
- which context has priority
- which context may be loaded
- how context is assembled
- what a complete Context Package looks like

Read these files in order:

1. [context_contract.md](context_contract.md)
2. [context_sources.md](context_sources.md)
3. [context_priority.md](context_priority.md)
4. [context_filters.md](context_filters.md)
5. [context_assembly.md](context_assembly.md)

These documents define what the Prompt Builder may receive.

The Prompt Builder must not bypass this layer.

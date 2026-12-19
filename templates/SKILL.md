---
name: agentic-journey
description: Agent-driven end-to-end journey testing. Use when the user wants to write or run an agentic journey suite (numbered markdown legs with replayable evidence and a verdict).
---

# agentic-journey

An agent-driven end-to-end test suite. Legs are numbered markdown files at the
bundle root (`<project>/agentic-journey/01_seed_data.md` … `99_restore.md`).
The agent runs each leg for real — curl, a script, or a browser — and records
what happened in `runs/<timestamp>/verdict.md` with evidence a human can
rerun.

## Two modes

### 1. Write a suite

The user asks for a suite to be written, or for new legs. Write the legs
first, from the user's stated scope. Lock the scope before running anything.

- Number them `NN_<what the leg does>.md`, e.g. `01_seed_data.md`,
  `02_login.md`, `03_attempt_broken_access.md`, `99_restore.md`.
- Always include a restore leg (`99_restore.md`) that undoes the suite.
- Use `templates/leg.md` as the skeleton.
- Do not make it up as you go. If a leg is not written, it is not in scope.

### 2. Run a suite

Gate: the legs must already exist and cover what the user asked to test.
If they do not, stop and write them first — do not improvise the scope
during a run.

When requirements are met, fire away. Read `agentic-journey/AGENTS.md` for
the project's operating rules before running: it holds what the target is,
how to authenticate, where evidence goes, and project-specific setup. It is
user-edited per project.

## Operating rules

Do not carry run rules in this file. They live in
`<project>/agentic-journey/AGENTS.md`. Read it before either mode touches
the project.

---
name: agentic-journey
description: Install the agentic-journey bundle into a project. Use when the user points you at the agentic-journey repo and asks you to set up an agent-driven e2e journey suite.
---

# agentic-journey — installer

This file is the installer. It is NOT the operating skill. Once installed,
the operating skill lives in your agent's skill directory as
`agentic-journey/SKILL.md` (wherever that harness keeps skills), and its
per-project rules live at `<project>/agentic-journey/AGENTS.md`.

## Install steps

1. Ask the user for the target project directory if it is not obvious.
   The bundle goes at `<project>/agentic-journey/`.
2. Clone this repo there:
   `git clone https://github.com/edchtzwe/agentic-journey.git <project>/agentic-journey`
   (if the directory already exists, do not re-clone or delete it).
3. Create-if-not-exists the router skill `agentic-journey/SKILL.md` in your
   agent's skill directory, from `templates/SKILL.md` in the clone. Never
   overwrite an existing file.
4. Create-if-not-exists `<project>/agentic-journey/AGENTS.md`
   from `templates/AGENTS.md` in the clone. Never overwrite an existing file.
5. Add `agentic-journey/` to `<project>/.git/info/exclude` if not already
   listed. Do not use `.gitignore`.
6. Tell the user the next step: edit `agentic-journey/AGENTS.md` for their
   project, then write the legs before any run.

## Rules

- Create-if-not-exists only. Existing legs, runs, scripts, `AGENTS.md` and
  the router skill are the user's and must never be clobbered.
- Do not commit anything. The bundle is excluded from the project's git.
- Do not run a journey as part of installation.
- Updates are explicit: `git -C agentic-journey pull` when the user asks.

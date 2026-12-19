# agentic-journey — operating rules for this project

Seeded from `templates/AGENTS.md`. Edit freely — this file is yours.
Everything a run does should be recorded here so it can be repeated.

## Project

- Target: (edit) what system is under test, base URL
- Stack: (edit)
- Where the suite lives: `agentic-journey/` at the project root

## Legs

- Numbered markdown at the bundle root: `01_seed_data.md` … `99_restore.md`.
- Write legs before running them; the leg list is the scope contract.
- Every suite ends with a restore leg that undoes its state.

## Runs

- One directory per run: `agentic-journey/runs/<timestamp>/`
  (e.g. `20261219T010000Z`).
- `verdict.md` is always present: one section per leg, each with exactly one
  verdict — `PASS`, `FAIL`, `WARN` or `INCONCLUSIVE` — and links to evidence.
- Never round an incomplete leg up to `PASS`; use `INCONCLUSIVE` and say why.

## Evidence

- Every finding carries evidence. A success case can be a text file holding
  the commands and the responses.
- Evidence is written by the agent, not by a parser. The agent looks at the
  actual response and writes the finding.
- Format per request: a comment saying what the command attempts to achieve,
  then the full command (including how a token is minted into `$TOKEN`), then
  the response including headers and body.
- Long command blocks may live in `agentic-journey/scripts/<name>.sh` and be
  referenced from `verdict.md` / the evidence file, so a human can rerun them
  with `bash agentic-journey/scripts/<name>.sh`.
- Never commit live credentials or tokens. Evidence references env vars.

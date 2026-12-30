---
name: agentic-journey
description: Agent-driven end-to-end journey testing. Use when the user wants to write or run an agentic journey suite (numbered markdown legs with replayable evidence and a verdict).
---

# agentic-journey

Agentic journey is **agentic TDD**, not just a record of what the system
currently does. Agreed product acceptance criteria define the desired behavior;
journey legs are executable-by-an-agent tests of those criteria. Its purpose is
to establish whether the implementation meets them and record reproducible
findings. Those findings can facilitate implementation, and artifacts may be
reused as PR or ticket evidence. Implementation and PR management are outside
the skill.

Legs are numbered markdown files at the bundle root
(`<project>/agentic-journey/01_seed_data.md` … `99_restore.md`). The agent
runs each leg for real — curl, a script, or a browser — and records what
happened in `runs/<timestamp>/verdict.md` with evidence a human can rerun.

## TDD development loop

1. Start with established acceptance criteria and agreed scope. Ask the user for
   the criteria if they are not supplied. If the user cannot provide them, ask
   them to establish them first, explain it is almost impossible to proceed without
   them, and ask how they want to proceed. Do not offer to help establish
   acceptance criteria, and do not propose a methodology for establishing them.
   Do not invent or infer criteria from the ticket or code. Do not write or run
   TDD legs until the criteria and scope are established. Ask for clarification
   when supplied criteria are ambiguous. Engineering checks still apply, but do
   not replace product outcomes.
2. Write and lock legs that assert the **correct** outcomes before changing
   implementation. For example, assert that user B cannot see user A's
   purchases; do not assert that the current access-control defect is expected.
3. Run the relevant legs against the current implementation, before the fix.
   A genuine red baseline is an observed mismatch between the expected product
   outcome and actual behavior. Missing setup, unavailable tools, or an
   incomplete test are `INCONCLUSIVE`, not proof of a red baseline. If an
   assertion already passes, record that honestly; investigate rather than
   manufacture a failure or silently change the assertion.
4. After an implementation change is made outside this skill, rerun the same
   scoped assertions when requested and show the red-to-green result. Do not
   weaken or rewrite the expected outcome to obtain a pass. Record remaining
   failures and incomplete checks honestly.
5. Produce reusable, sanitized evidence of the journey, with rerunnable actions,
   request/response evidence, and screenshots where useful. Keep baseline and
   post-change evidence distinguishable; artifacts alone do not prove that the
   relevant criteria pass.

## Frontend-first discovery

When the agreed scope has a frontend, prefer a scoped frontend discovery leg
before source-code exploration. Use an available headless browser or browser
relay; do not assume either is available. Observe only approved origins and
flows. Capture navigated frontend URLs separately from network requests:
method, URL, response status, redirects, and relevant request/response headers.
Capture request bodies or responses only where needed to understand and rerun
the scoped behavior. Include actions and screenshots where useful.

Use the observed traffic to plan reproducible curl legs, accounting for session
setup, CSRF, request order and other prerequisites; a URL or headers alone do
not guarantee replay. The observed traffic may also help trace requests to
routes and controllers outside this skill. Discovery and test execution stay
within prewritten, locked legs: if observation reveals a need for new steps,
stop and agree/write a new scope before running them. Record discovery separately if necessary; do not
improvise extra actions in a test run.

Protect credentials and private data in all artifacts, including URLs, headers,
bodies, browser recordings and screenshots. Redact cookies, authorization
headers, tokens, passwords and sensitive data; use placeholders or environment
variables in replay instructions. Never persist raw secrets in evidence.

## Two modes

### 1. Write a suite

The user asks for a suite to be written, or for new legs. Write the legs
first, from the established acceptance criteria and agreed scope. Lock the
scope before running anything.

- Number them `NN_<what the leg does>.md`, e.g. `01_seed_data.md`,
  `02_login.md`, `03_attempt_broken_access.md`, `99_restore.md`.
- Always include a restore leg (`99_restore.md`) that undoes the suite.
- Use `templates/leg.md` as the skeleton.
- Do not make it up as you go. If a leg is not written, it is not in scope.
- `00-sample-curl.md` and `00-sample-fe.md` are fixtures showing the
  expected format — never run them against a real system.

### 2. Run a suite

Gate: the legs must already exist and cover what the user asked to test.
If they do not, stop and write them first — do not improvise the scope
during a run.

When requirements are met, fire away. Read `agentic-journey/AGENTS.md` for
the project's operating rules before running: it holds what the target is,
how to authenticate, where evidence goes, and project-specific setup. It is
user-edited per project.

## Verdict rules

- `runs/<timestamp>/verdict.md` is written every run — always.
- One section per leg, each with exactly one verdict: `PASS`, `FAIL`,
  `WARN` or `INCONCLUSIVE`.
- Evidence files sit beside `verdict.md` in the run directory (no
  `evidence/` subdirectory), numbered in run order: `01_<slug>.txt`,
  `02_<slug>.txt`, …
- Every finding carries evidence a human can rerun. Never round an
  incomplete leg up to `PASS`.

## Operating rules

Do not carry run rules in this file. They live in
`<project>/agentic-journey/AGENTS.md`. Read it before either mode touches
the project.

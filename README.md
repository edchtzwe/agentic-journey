# agentic-journey

Agent-driven end-to-end journey testing with replayable evidence.

A "journey" is a numbered set of markdown legs (seed data, log in, attempt the
broken access, restore) that an agent runs for real — curls, scripts or a
browser — and records in a verdict file with evidence a human can rerun.

It is MIT licensed. It is not a test runner. No linter decides pass or fail:
the agent looks at the actual responses and writes the finding. The evidence
exists so a human can reproduce every claim by running the same commands.

## Layout (inside an installed project)

```
<project>/
  agentic-journey/                 # clone of this repo — excluded via .git/info/exclude
    AGENTS.md                      # project operating rules (seeded from templates/AGENTS.md)
    01_seed_data.md                # legs, at the bundle root
    02_login.md
    99_restore.md
    00-sample-curl.md              # fixtures showing the expected leg format
    00-sample-fe.md
    runs/
      20261219T010000Z/
        verdict.md                 # always present, one section per leg
        01_<slug>.txt              # evidence, numbered in run order, beside verdict.md
      00-sample-curl/              # fixture runs showing verdict + evidence format
      00-sample-fe/
    scripts/                       # long commands referenced from evidence/verdict
      00-sample-curl-version.sh
  <your-skill-dir>/agentic-journey/SKILL.md   # router skill (from templates/SKILL.md)
```

There is no `evidence/` subdirectory — evidence files sit beside
`verdict.md` in the run directory, numbered in run order.

## Verdict vocabulary

Every leg gets exactly one:

| Verdict        | Meaning                                                         |
| :------------- | :-------------------------------------------------------------- |
| `PASS`         | Leg did what the leg said, evidence attached.                    |
| `FAIL`         | Expected behaviour did not hold; evidence attached.              |
| `WARN`         | Something surprising was observed; not the leg's failure.        |
| `INCONCLUSIVE` | Could not run or could not determine; state why.                 |

Partial results stay honest: a leg that did not fully run is `INCONCLUSIVE`,
never rounded up to `PASS`.

## Install

Point your agent at this repo and ask it to install the skill. The agent
clones this repo into `<project>/agentic-journey/`, writes the router skill
into the agent's own skill directory if absent, seeds `AGENTS.md` from
`templates/AGENTS.md` if absent, and adds `agentic-journey/` to
`.git/info/exclude` if absent. See `SKILL.md`.

## Repo contents

- `SKILL.md` — installer skill (the one a user points their agent at)
- `templates/SKILL.md` — the router skill installed into the user's project
- `templates/AGENTS.md` — operating rules for running a journey in a project
- `templates/leg.md` — leg document skeleton
- `templates/verdict.md` — run verdict skeleton
- `00-sample-curl.md`, `00-sample-fe.md` — fixture legs
- `runs/00-sample-curl/`, `runs/00-sample-fe/` — fixture runs (verdict + evidence)
- `scripts/00-sample-curl-version.sh` — fixture script referenced from evidence
- `tests/` — package sanity checks (CI)

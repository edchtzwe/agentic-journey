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
    runs/
      20261219T010000Z/
        verdict.md                 # always present, one section per leg
        evidence/                  # .txt evidence files referenced from verdict.md
    scripts/                       # long commands referenced from evidence/verdict
  skills/agentic-journey/SKILL.md  # installed router skill (from templates/SKILL.md)
```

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
clones this repo into `<project>/agentic-journey/`, writes
`skills/agentic-journey/SKILL.md` if absent, seeds `AGENTS.md` from
`templates/AGENTS.md` if absent, and adds `agentic-journey/` to
`.git/info/exclude` if absent. See `SKILL.md`.

## Repo contents

- `SKILL.md` — installer skill (the one a user points their agent at)
- `templates/SKILL.md` — the router skill installed into the user's project
- `templates/AGENTS.md` — operating rules for running a journey in a project
- `templates/leg.md` — leg document skeleton
- `templates/verdict.md` — run verdict skeleton
- `tests/` — package sanity checks (CI)

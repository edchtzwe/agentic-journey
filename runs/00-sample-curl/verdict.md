# Verdict — 00-sample-curl (fixture run)

- Target: http://localhost:8000
- Skill commit: (fixture — no real run)
- Legs: 00-sample-curl.md

## 00-sample-curl.md

**WARN** — Broken access control found: a non-admin token could read another user's data.

Evidence:

- `01_mint-jwt-token.txt` — token mint succeeded (`200 OK`).
- `02_access-other-user-data.txt` — **finding**: non-admin token returned `200 OK` and exposed user `user_bob`'s data. Should have been `403`.
- `03_access-other-user-data-admin.txt` — admin token returned `200 OK` as expected; confirms the endpoint is reachable and the difference is purely the token's role claim.

## Summary

The endpoint `/api/users/{id}` does not check the caller's role. A standard
user token minted via the normal login flow can read any user's data by ID.
An admin token behaves identically, which confirms the endpoint works but
the authorization check is missing. Recommend adding a role check on the
handler before this ships.

# 00_sample_fe

## Goal

Demonstrate the full evidence format for a browser-driven leg: how steps,
browser context and outcomes are recorded when there is no single curl to
capture. This is a fixture — no real system is contacted.

## Preconditions

- A target system with a login page and an admin-only page
  (illustrated with a fake `http://localhost:3000`).
- No real credentials in the evidence file.

## Steps

1. Open the login page and submit valid credentials for a standard user.
   Confirm the session cookie is set.
2. Navigate to the admin-only page (`/admin`).
   Record what is rendered.

## Expected result

- Step 1 succeeds and a session cookie is present.
- Step 2 should show a "403 — forbidden" page for a standard user.
  If it renders admin content, that is a finding: broken access control.

## Evidence to capture

- One `.txt` per attempt, numbered in run order, sitting beside
  `verdict.md` in the run directory.
- Each evidence file: the browser steps taken (URL, action, outcome),
  the session cookie name and value, and the response or rendered page
  status.

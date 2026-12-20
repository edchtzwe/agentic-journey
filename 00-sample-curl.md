# 00_sample_curl

## Goal

Demonstrate the full evidence format for a curl-based leg: what a request
comment looks like, what a response capture looks like, and how findings
and passes are recorded. This is a fixture — no real system is contacted.

## Preconditions

- A target system with an auth endpoint (illustrated with a fake
  `http://localhost:8000`).
- No real credentials in the evidence file.

## Steps

1. Mint a JWT token into `$TOKEN` using a full, rerunnable command.
2. Attempt to access another user's data with a non-admin token.
   Record the response.
3. Attempt to access another user's data with an admin token.
   Record the response.

## Expected result

- Step 2 should be denied (`403`).
- Step 3 should succeed (`200`) — an admin can read other users' data.
  If step 2 returns `200`, that is a finding: broken access control.

## Evidence to capture

- One `.txt` per attempt, numbered in run order, sitting beside
  `verdict.md` in the run directory.
- Each evidence file: a comment saying what the command attempts to
  achieve, the full command (including the token mint), then the response
  with headers and body.

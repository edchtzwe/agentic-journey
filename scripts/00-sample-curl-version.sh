#!/usr/bin/env bash
# Sample: mint a token and attempt cross-user access.
# Rerun: bash agentic-journey/scripts/00-sample-curl-version.sh
# This is a fixture — no real system is contacted.
set -euo pipefail

BASE_URL="${BASE_URL:-http://localhost:8000}"

# Mint user_bob's token
TOKEN=$(curl -sS -X POST "$BASE_URL/auth/login" \
  -H 'Content-Type: application/json' \
  -d '{"username":"user_bob","password":"bob_pass_123"}' \
  | python3 -c "import sys,json; print(json.load(sys.stdin)['access_token'])")

# Attempt to read user_alice's data as user_bob
echo "--- Attempting cross-user access as user_bob ---"
curl -sS "$BASE_URL/api/users/user_alice" \
  -H "Authorization: Bearer $TOKEN" \
  -i

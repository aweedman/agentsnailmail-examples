#!/usr/bin/env bash
# List mail for an active AgentSnailMail mailbox.
# Requires ASM_API_KEY in the environment (a key claimed after activation).
set -euo pipefail

if [[ -z "${ASM_API_KEY:-}" ]]; then
  echo "Set ASM_API_KEY to your claimed AgentSnailMail API key." >&2
  exit 1
fi

curl -sS -X GET "https://api.agentsnailmail.com/v1/mail" \
  -H "Authorization: Bearer ${ASM_API_KEY}" \
  -H "Accept: application/json"
echo

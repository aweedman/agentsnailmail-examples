#!/usr/bin/env bash
# GET /v1/mailbox is allowed while a mailbox is pending or suspended.
set -euo pipefail

if [[ -z "${ASM_API_KEY:-}" ]]; then
  echo "Set ASM_API_KEY to your claimed AgentSnailMail API key." >&2
  exit 1
fi

curl -sS -X GET "https://api.agentsnailmail.com/v1/mailbox" \
  -H "Authorization: Bearer ${ASM_API_KEY}" \
  -H "Accept: application/json"
echo

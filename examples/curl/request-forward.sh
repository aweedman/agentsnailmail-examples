#!/usr/bin/env bash
# Request a real AgentSnailMail forward over MCP (tools/call request_forward).
# There is no public demo. This calls the production API and creates a
# billable forward ($5 plus postage). Replace the placeholder mail item id
# and address before running, and only run it when you intend to forward
# a real item.
set -euo pipefail

if [[ -z "${ASM_API_KEY:-}" ]]; then
  echo "Set ASM_API_KEY to your claimed AgentSnailMail API key." >&2
  exit 1
fi

PAYLOAD='{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "request_forward",
    "arguments": {
      "id": "REPLACE_MAIL_ID",
      "address": {
        "name": "REPLACE recipient name",
        "line1": "REPLACE street address",
        "city": "REPLACE city",
        "state": "CA",
        "postal_code": "94111"
      },
      "delivery": "standard"
    }
  }
}'

if printf '%s' "$PAYLOAD" | grep -q 'REPLACE'; then
  echo "Replace the placeholder mail item id and address in this script first." >&2
  exit 1
fi

echo "This will create a real, billable forward (\$5 plus postage) at api.agentsnailmail.com." >&2
echo "There is no demo mailbox. Press Ctrl-C to cancel, or Enter to continue." >&2
read -r

curl -sS -X POST "https://api.agentsnailmail.com/mcp" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "Authorization: Bearer ${ASM_API_KEY}" \
  -d "$PAYLOAD"
echo

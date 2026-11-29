#!/usr/bin/env bash
# Start a real AgentSnailMail signup over MCP (tools/call start_signup).
# There is no public demo. This calls the production API and emails the named owner.
# Replace the placeholder owner details before running, and only run it
# when you intend to open a mailbox.
set -euo pipefail

PAYLOAD='{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "start_signup",
    "arguments": {
      "owner": {
        "legal_name": "REPLACE with the human signer legal name",
        "email": "REPLACE@example.com",
        "phone": "+1-415-555-0100"
      },
      "box_type": "business",
      "term": "six_month",
      "scan_plan": "pay_per_scan"
    }
  }
}'

if printf '%s' "$PAYLOAD" | grep -q 'REPLACE'; then
  echo "Replace the placeholder owner details in this script first." >&2
  exit 1
fi

echo "This will start a live signup at api.agentsnailmail.com and email the owner." >&2
echo "There is no demo mailbox. Press Ctrl-C to cancel, or Enter to continue." >&2
read -r

curl -sS -X POST "https://api.agentsnailmail.com/mcp" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d "$PAYLOAD"
echo

# The result includes signup_id and a one-time claim_token.
# Store the claim_token; it is shown once. Use get_signup_status until
# status is ready, then claim_signup once to receive the first API key.

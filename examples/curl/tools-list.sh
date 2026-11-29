#!/usr/bin/env bash
# List tools from the public AgentSnailMail MCP server. No API key required.
# tools/list currently returns all 23 tools; calling a mailbox tool still needs a key.
set -euo pipefail

curl -sS -X POST "https://api.agentsnailmail.com/mcp" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
echo

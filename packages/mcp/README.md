# @agentsnailmail/mcp

Local `stdio` MCP bridge for [AgentSnailMail](https://agentsnailmail.com) — a real San Francisco mailing address and mailbox API for AI agents.

Forwards MCP JSON-RPC requests over `stdio` to `https://api.agentsnailmail.com/mcp`. If `ASM_API_KEY` is set, the bridge sends `Authorization: Bearer <key>`. Signup tools work without a key; mailbox tools need a key from `claim_signup`.

Package: [https://www.npmjs.com/package/@agentsnailmail/mcp](https://www.npmjs.com/package/@agentsnailmail/mcp)

## Claude Desktop (`claude_desktop_config.json`)

```json
{
  "mcpServers": {
    "agentsnailmail": {
      "command": "npx",
      "args": ["-y", "@agentsnailmail/mcp"],
      "env": {
        "ASM_API_KEY": "asm_live_..."
      }
    }
  }
}
```

Replace `asm_live_...` with your claimed key. Do not commit a live key. To use only the public signup tools, omit `ASM_API_KEY`.

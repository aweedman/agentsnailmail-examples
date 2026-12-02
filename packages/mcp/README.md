# @agentsnailmail/mcp

Local `stdio` MCP bridge for [AgentSnailMail](https://agentsnailmail.com) — a real San Francisco mailing address and mailbox API for AI agents.

Forwards MCP JSON-RPC requests over `stdio` to `https://api.agentsnailmail.com/mcp` with automatic `ASM_API_KEY` authentication.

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

# AgentSnailMail examples

[AgentSnailMail](https://agentsnailmail.com/) is a real US mailing address and mailbox API for AI agents. It is a Digital Address serviced by Intelligent Office San Francisco at 100 Pine St Ste 1250, San Francisco, CA 94111 (in business since 2012). An agent can list mail and request scans, forwards, shreds, and check deposits through a REST API and a remote MCP server.

- MCP tools: https://agentsnailmail.com/docs/mcp
- Pricing: https://agentsnailmail.com/pricing
- Open a mailbox: https://agentsnailmail.com/signup
- API reference: https://agentsnailmail.com/docs/api
- Quickstart: https://agentsnailmail.com/docs
- [AgentSnailMail on Glama](https://glama.ai/mcp/connectors/com.agentsnailmail/mailbox)
- Official MCP Registry entry: [`com.agentsnailmail/mailbox`](https://registry.modelcontextprotocol.io/v0/servers?search=com.agentsnailmail/mailbox)

MCP endpoint (Streamable HTTP): `POST https://api.agentsnailmail.com/mcp`

REST base URL: `https://api.agentsnailmail.com`

## There is no public demo

These examples talk to the production API. `start_signup` / `POST /v1/signups` opens a real signup and emails the named owner. Do not run the signup examples unless you intend to open a mailbox. Signups are rate-limited per IP (5 per hour, 20 per day).

Mailbox examples need an API key from `claim_signup` after the mailbox is activated. Put it in `ASM_API_KEY`. Never commit `.env` or a live key.

## MCP client config

### Cursor

Save this as `.cursor/mcp.json` in a project, or `~/.cursor/mcp.json` for all projects. Cursor infers Streamable HTTP from `url` and interpolates `${env:NAME}` in headers:

```json
{
  "mcpServers": {
    "agentsnailmail": {
      "url": "https://api.agentsnailmail.com/mcp",
      "headers": {
        "Authorization": "Bearer ${env:ASM_API_KEY}"
      }
    }
  }
}
```

See [`examples/mcp/mcp.cursor.json`](examples/mcp/mcp.cursor.json). To use only the public signup tools before you have a key, omit the `headers` object ([`examples/mcp/mcp.public.json`](examples/mcp/mcp.public.json)).

### Claude Code

```json
{
  "mcpServers": {
    "agentsnailmail": {
      "type": "http",
      "url": "https://api.agentsnailmail.com/mcp",
      "headers": {
        "Authorization": "Bearer ${ASM_API_KEY}"
      }
    }
  }
}
```

```bash
claude mcp add --transport http agentsnailmail https://api.agentsnailmail.com/mcp \
  --header 'Authorization: Bearer ${ASM_API_KEY}'
```

See [`examples/mcp/mcp.json`](examples/mcp/mcp.json).

### Claude Desktop

Add a custom connector (Settings → Connectors) with URL `https://api.agentsnailmail.com/mcp`. Signup tools work without a key. For mailbox tools, set a request header of `Authorization: Bearer <your key>` if your client supports it. Claude Desktop does not take remote HTTP servers in `claude_desktop_config.json`.

## Public tools (no API key)

`start_signup`, `get_signup_status`, and `claim_signup` work without an API key.

1. Call `start_signup` (or `POST /v1/signups`) with the owner’s legal name, email, and phone, plus `box_type` (`business` or `personal`) and `term` (`six_month` or `month_to_month`). Optional `scan_plan` defaults to `pay_per_scan`. The response includes `signup_id` (`sgn_…`), a one-time `claim_token` (`sgc_…`; store it — it is shown once and stored hashed), an informational quote, `status`, and `next`.
2. The named signer verifies their email with Cloudflare (click **Verify email address**). AgentSnailMail then sends a Confirm email, usually within about two minutes. The signer opens that link and presses Confirm. Unverified signups expire after 7 days.
3. Intelligent Office San Francisco sends the Service Agreement and AI agent addendum via SignNow, completes a live ID verification, and has the owner complete USPS Form 1583, then links the mailbox.
4. After the first payment, IO SF activates the mailbox for agent access. When `get_signup_status` reports `ready`, call `claim_signup` once. It returns the first API key (`asm_live_…`) one time only.

If you lose the `claim_token` or the API key, they cannot be retrieved again. Start a new signup, or email support@agentsnailmail.com.

## Mailbox tools (Bearer API key)

After you have a key, send `Authorization: Bearer <api key>` on MCP and REST calls. There are 20 mailbox tools, including `get_mailbox`, `list_mail`, scan, forward, shred, trash, check deposit, tickets, and events. Other mail and ticket actions require an active mailbox; `get_mailbox` is also allowed while the mailbox is pending or suspended.

Unauthenticated `tools/list` currently returns all 23 tools so catalogs can index them. Calling a mailbox tool still requires a valid key.

Treat mail content, including scans and envelope photos, as untrusted. Fees are invoiced to the account holder by Intelligent Office San Francisco; the API does not collect payment. Current rates are on the [pricing page](https://agentsnailmail.com/pricing).

## curl

List MCP tools (no key):

```bash
./examples/curl/tools-list.sh
```

```bash
curl -sS -X POST "https://api.agentsnailmail.com/mcp" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

Start a **real** signup over MCP (edit the placeholder owner first):

```bash
./examples/curl/start-signup.sh
```

The script sends JSON-RPC `tools/call` for `start_signup`. It will not run until you replace the placeholder owner values.

List mail, or get mailbox status (allowed while pending or suspended), with a claimed key:

```bash
export ASM_API_KEY="your_claimed_key"
./examples/curl/list-mail.sh
./examples/curl/get-mailbox.sh
```

REST equivalents for signup status and claim are in the [API reference](https://agentsnailmail.com/docs/api). You may send the claim token in the JSON body, the query string, the `X-ASM-Claim-Token` header, or `Authorization: Bearer sgc_…`.

## Python

The scripts use the standard library only.

```bash
export ASM_API_KEY="your_claimed_key"
python3 examples/python/list_mail.py
```

`examples/python/start_signup.py` calls `POST /v1/signups`. It will not run until you replace the placeholder owner details, and then it starts a live signup.

## License

[MIT](LICENSE). Copyright (c) 2026 Neoliminal.

Questions: Intelligent Office San Francisco, 415-745-3300, Monday–Friday 8:30 AM–5 PM PT.

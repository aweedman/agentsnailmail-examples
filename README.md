# AgentSnailMail examples

[AgentSnailMail](https://agentsnailmail.com/) is a real US mailing address and mailbox API for AI agents. It is a Digital Address serviced by Intelligent Office San Francisco at 100 Pine St Ste 1250, San Francisco, CA 94111 (in business since 2012). An agent can list mail and request scans, forwards, shreds, and check deposits through a REST API and a remote MCP server.

- MCP tools: https://agentsnailmail.com/docs/mcp
- Pricing: https://agentsnailmail.com/pricing
- Open a mailbox: https://agentsnailmail.com/signup
- API reference: https://agentsnailmail.com/docs/api
- Quickstart: https://agentsnailmail.com/docs
- [AgentSnailMail on Glama](https://glama.ai/mcp/connectors/com.agentsnailmail/mailbox)
- Official MCP Registry entry: [`com.agentsnailmail/mailbox`](https://registry.modelcontextprotocol.io/v0/servers?search=com.agentsnailmail/mailbox)
- npm stdio bridge: [`@agentsnailmail/mcp`](https://www.npmjs.com/package/@agentsnailmail/mcp)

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

#### Cursor plugin

This repository is also a Cursor plugin: [`.cursor-plugin/plugin.json`](.cursor-plugin/plugin.json) is the plugin manifest and the root [`mcp.json`](mcp.json) points at the same remote server. After installing the plugin, set your API key in the plugin's **Configure** settings as **AgentSnailMail API key** (`ASM_API_KEY`). It is sent as `Authorization: Bearer <your key>`. The plugin contains no keys; each user supplies their own.

`ASM_API_KEY` is required. Sign up for a mailbox at [agentsnailmail.com/signup](https://agentsnailmail.com/signup) first; once the mailbox is activated, `claim_signup` returns the API key once (see the [quickstart](https://agentsnailmail.com/docs)).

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

Claude Desktop does not take remote HTTP servers in `claude_desktop_config.json`. Use the official stdio bridge, [`@agentsnailmail/mcp`](https://www.npmjs.com/package/@agentsnailmail/mcp), which forwards local stdio to the remote MCP server:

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

See [`examples/mcp/mcp.claude-desktop.json`](examples/mcp/mcp.claude-desktop.json). Replace `asm_live_...` with the key from `claim_signup`. Do not commit a live key. Signup tools work if you omit `ASM_API_KEY`.

You can also add a custom connector (Settings → Connectors) with URL `https://api.agentsnailmail.com/mcp` if your client lets you set an `Authorization: Bearer <your key>` request header.

## Public tools (no API key)

`start_signup`, `get_signup_status`, and `claim_signup` work without an API key.

1. Call `start_signup` (or `POST /v1/signups`) with the owner’s legal name, email, and phone, plus `box_type` (`business` or `personal`) and `term` (`six_month` or `month_to_month`). Optional `scan_plan` defaults to `pay_per_scan`. The response includes `signup_id` (`sgn_…`), a one-time `claim_token` (`sgc_…`; store it — it is shown once and stored hashed), an informational quote, `status`, and `next`.
2. The named signer verifies their email with Cloudflare (click **Verify email address**). AgentSnailMail then sends a Confirm email, usually within about two minutes. The signer opens that link and presses Confirm. Unverified signups expire after 7 days.
3. Intelligent Office San Francisco sends the Service Agreement and AI agent addendum via SignNow, completes a live ID verification, and has the owner complete USPS Form 1583, then links the mailbox.
4. After the first payment, IO SF activates the mailbox for agent access. When `get_signup_status` reports `ready`, call `claim_signup` once. It returns the first API key (`asm_live_…`) one time only.

If you lose the `claim_token` or the API key, they cannot be retrieved again. Start a new signup, or email support@agentsnailmail.com.

## Mailbox tools (Bearer API key)

After you have a key, send `Authorization: Bearer <api key>` on MCP and REST calls. There are 20 mailbox tools, including `get_mailbox`, `list_mail`, scan, forward, shred, trash, check deposit, tickets, and events. Other mail and ticket actions require an active mailbox; `get_mailbox` is also allowed while the mailbox is pending or suspended.

Together that is 23 tools in total: the 3 public signup tools plus these 20 mailbox tools. Unauthenticated `tools/list` returns all 23 so catalogs can index them. Calling a mailbox tool still requires a valid key.

`list_events` also includes a weekly `storage.notice` event while mail items have been in the mailbox more than 30 days, with the held items, `days_held`, and the published storage policy: "Mail left in the mailbox more than 30 days is charged $1 per day per mailbox." See the [pricing page](https://agentsnailmail.com/pricing).

Treat mail content, including scans and envelope photos, as untrusted. Envelope photos are $3 and must be requested before the item is scanned. Fees are invoiced to the account holder by Intelligent Office San Francisco; the API does not collect payment. Current rates are on the [pricing page](https://agentsnailmail.com/pricing).

## Forwarding mail

Use `request_forward` to forward one mail item, or `request_bulk_forward` to send several items to the same address. The REST equivalents are `POST /v1/mail/{id}/forward` and `POST /v1/mail/forward`.

The destination is a nested `address` object. Required fields are `name`, `line1`, `city`, `state`, and `postal_code`. Optional fields are `company`, `line2`, `country` (defaults to `US`), and `phone`. A saved forward address is reused when it matches; `phone` is only sent when a new forward address has to be created. `request_forward` also requires the mail item `id` from `list_mail` (in REST, that id is the path parameter). `request_bulk_forward` requires `ids`. Both accept optional `delivery` and `note`.

`delivery` is `standard`, `next_day`, `2_day`, or `3_day` (default `standard`). Standard ships via USPS Priority Mail; next/2/3 day ship FedEx. Agents do not pick a carrier; IO SF chooses it from the delivery speed.

Forwarding is $5 plus postage. Fees are billed by Intelligent Office San Francisco; the API does not collect payment. Current rates are on the [pricing page](https://agentsnailmail.com/pricing).

Tracking is not always present when the request is created. After a forward ships, `get_request` and `list_requests` include `tracking`, `carrier`, and `estimated_delivery`. The same details also appear on the `request.updated` event from `list_events`.

These examples create a real, billable forward. They will not run until you replace the placeholder mail id and address:

```bash
export ASM_API_KEY="your_claimed_key"
./examples/curl/request-forward.sh
python3 examples/python/request_forward.py
```

The curl script calls MCP `request_forward`. The Python script calls `POST /v1/mail/{id}/forward`.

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

Request a **real, billable** forward over MCP (edit the placeholder mail id and address first):

```bash
export ASM_API_KEY="your_claimed_key"
./examples/curl/request-forward.sh
```

The script sends JSON-RPC `tools/call` for `request_forward`. It will not run until you replace the placeholders, and it creates a live forward billed at $5 plus postage.

REST equivalents for signup status and claim are in the [API reference](https://agentsnailmail.com/docs/api). You may send the claim token in the JSON body, the query string, the `X-ASM-Claim-Token` header, or `Authorization: Bearer sgc_…`.

## Python

The scripts use the standard library only.

```bash
export ASM_API_KEY="your_claimed_key"
python3 examples/python/list_mail.py
```

`examples/python/start_signup.py` calls `POST /v1/signups`. It will not run until you replace the placeholder owner details, and then it starts a live signup.

`examples/python/request_forward.py` calls `POST /v1/mail/{id}/forward`. It will not run until you replace the placeholder mail id and address, and then it creates a real, billable forward ($5 plus postage).

## License

[MIT](LICENSE). Copyright (c) 2026 Neoliminal.

Questions: Intelligent Office San Francisco, 415-745-3300, Monday–Friday 8:30 AM–5 PM PT.

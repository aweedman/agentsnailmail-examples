#!/usr/bin/env python3
"""Request a real AgentSnailMail forward over REST. There is no public demo.

This calls POST /v1/mail/{id}/forward on the production API and creates a
billable forward ($5 plus postage). Replace the placeholder mail item id
and address, and only run it when you intend to forward a real item.
Stdlib only.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request

API = "https://api.agentsnailmail.com"

# Replace these before running.
MAIL_ID = "REPLACE_MAIL_ID"
ADDRESS = {
    "name": "REPLACE recipient name",
    "line1": "REPLACE street address",
    "city": "REPLACE city",
    "state": "CA",
    "postal_code": "94111",
}
# Optional: standard (default), next_day, 2_day, or 3_day.
DELIVERY = "standard"

PAYLOAD = {
    "address": ADDRESS,
    "delivery": DELIVERY,
}


def main() -> int:
    key = os.environ.get("ASM_API_KEY")
    if not key:
        print("Set ASM_API_KEY to your claimed AgentSnailMail API key.", file=sys.stderr)
        return 1

    if "REPLACE" in MAIL_ID or any("REPLACE" in str(v) for v in ADDRESS.values()):
        print("Replace the placeholder mail item id and address in this file first.", file=sys.stderr)
        return 1

    print(
        "This will create a real, billable forward ($5 plus postage) at api.agentsnailmail.com.",
        file=sys.stderr,
    )
    try:
        input("There is no demo mailbox. Press Ctrl-C to cancel, or Enter to continue.")
    except EOFError:
        print("Canceled (no TTY).", file=sys.stderr)
        return 1

    data = json.dumps(PAYLOAD).encode("utf-8")
    req = urllib.request.Request(
        f"{API}/v1/mail/{MAIL_ID}/forward",
        data=data,
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req) as res:
            body = res.read().decode("utf-8")
            status = res.status
    except urllib.error.HTTPError as exc:
        print(exc.read().decode("utf-8", errors="replace"), file=sys.stderr)
        return 1

    print(f"HTTP {status}", file=sys.stderr)
    try:
        print(json.dumps(json.loads(body), indent=2))
    except json.JSONDecodeError:
        print(body)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

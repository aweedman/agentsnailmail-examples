#!/usr/bin/env python3
"""Start a real AgentSnailMail signup over REST. There is no public demo.

This calls the production API and emails the named owner. Replace the
placeholder owner details and only run it when you intend to open a mailbox.
"""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request

API = "https://api.agentsnailmail.com"

# Replace these before running.
OWNER = {
    "legal_name": "REPLACE with the human signer legal name",
    "email": "REPLACE@example.com",
    "phone": "+1-415-555-0100",
}

PAYLOAD = {
    "owner": OWNER,
    "box_type": "business",  # or "personal"
    "term": "six_month",  # or "month_to_month"
    "scan_plan": "pay_per_scan",
}


def main() -> int:
    if "REPLACE" in OWNER["legal_name"] or OWNER["email"].startswith("REPLACE"):
        print("Replace the placeholder owner details in this file first.", file=sys.stderr)
        return 1

    print(
        "This will start a live signup at api.agentsnailmail.com and email the owner.",
        file=sys.stderr,
    )
    try:
        input("There is no demo mailbox. Press Ctrl-C to cancel, or Enter to continue.")
    except EOFError:
        print("Canceled (no TTY).", file=sys.stderr)
        return 1

    data = json.dumps(PAYLOAD).encode("utf-8")
    req = urllib.request.Request(
        f"{API}/v1/signups",
        data=data,
        headers={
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
        parsed = json.loads(body)
    except json.JSONDecodeError:
        print(body)
        return 0

    print(json.dumps(parsed, indent=2))
    if "claim_token" in parsed:
        print(
            "Store claim_token now; it is shown once and cannot be retrieved later.",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

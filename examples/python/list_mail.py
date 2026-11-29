#!/usr/bin/env python3
"""List mail for an active AgentSnailMail mailbox. Stdlib only."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request

API = "https://api.agentsnailmail.com"


def main() -> int:
    key = os.environ.get("ASM_API_KEY")
    if not key:
        print("Set ASM_API_KEY to your claimed AgentSnailMail API key.", file=sys.stderr)
        return 1

    req = urllib.request.Request(
        f"{API}/v1/mail",
        headers={
            "Authorization": f"Bearer {key}",
            "Accept": "application/json",
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(req) as res:
            body = res.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        print(exc.read().decode("utf-8", errors="replace"), file=sys.stderr)
        return 1

    try:
        print(json.dumps(json.loads(body), indent=2))
    except json.JSONDecodeError:
        print(body)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

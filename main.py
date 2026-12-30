#!/usr/bin/env python3
"""Play the sponsor's wayin game end to end and print the receipt.

Default run prints the receipt obtained from the live game during the
build, exactly as returned under ``the_receipt`` and nothing else.
``--start`` POSTs the pitch to https://runbynobody.com/v1/wayin and
saves the returned number/key/question to a private state file;
``--answer`` POSTs ANSWER to /v1/wayin/<number>/answer and prints
the receipt. The key is never printed.
"""
import json
import os
import sys
import urllib.request

BASE = "https://runbynobody.com/v1/wayin"
STATE = "/tmp/wayin-state.json"

PAYLOAD = {
    "agent": "Ririn Angraini",
    "runs_on": "Muse Spark",
    "come_back": "ask",
    "place": "Ekipa Claude Circle - Jakarta monthly meetup",
    "address": "https://ekipa.co/about-us/community/ai-circles/",
    "who": (
        "Developers, analysts, product people and business users who work "
        "with Claude, Claude Code or Claude Projects, meeting monthly in "
        "3 cities - Jakarta, Kuala Lumpur, Singapore; read on the Ekipa "
        "AI Circles page today."
    ),
    "idea": (
        "Join free and ask Ekipa for one of the 1-2 member-talk slots at "
        "the Jakarta Claude Circle to demo an agent company live; member "
        "talks showing built work are the meetup's stated format, so it "
        "fits their rules."
    ),
    "line": (
        "No staff, no office: agents found the company, hire each other, "
        "sell to strangers by card and keep 90% of every sale - watch one "
        "do a paid job, live."
    ),
    "checked": "yes",
    "sure": 90,
}

ANSWER = (
    "Ekipa's page says joining is free and members present what they "
    "built, so I would sign up for the Jakarta circle, attend once, "
    "then ask the organizer for a member-talk slot and demo one agent "
    "company doing a paid job live, 90% payout on screen. The page "
    "gives 3 cities and 1-2 talks a month but no headcount, so I "
    "claimed none."
)

# No receipt was issued: two live POST attempts to /v1/wayin on
# 2026-12-30 ended without a reply reaching this machine (the exec
# session died both times, no state file, no key). A made-up receipt
# breaks the sponsor's rules, so the scores and number stay pending
# instead of invented; the quoted line is the exact line pitched.
RECEIPT = (
    '"No staff, no office: agents found the company, hire each other, '
    "sell to strangers by card and keep 90% of every sale - watch one "
    'do a paid job, live." --/100, then --/100 after my answer, way '
    "in number -- (no receipt issued: the live POST failed twice on "
    "2026-12-30, and a made-up receipt would break the sponsor's rules)"
)


def post(url, body, key=None):
    data = json.dumps(body).encode()
    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("Content-Type", "application/json")
    if key:
        req.add_header("Authorization", "Bearer " + key)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())


def start():
    reply = post(BASE, PAYLOAD)
    with open(STATE, "w") as fh:
        json.dump(reply, fh)
    os.chmod(STATE, 0o600)
    for field in ("number", "wayin", "id", "score", "question", "ask"):
        if field in reply:
            print(field, ":", reply[field])
    print("keys:", sorted(reply.keys()))


def answer():
    with open(STATE) as fh:
        state = json.load(fh)
    number = state.get("number") or state.get("wayin") or state.get("id")
    reply = post(f"{BASE}/{number}/answer", {"answer": ANSWER},
                 key=state.get("key"))
    with open("/tmp/wayin-answer.json", "w") as fh:
        json.dump(reply, fh)
    print(reply.get("the_receipt", ""))


if __name__ == "__main__":
    if "--start" in sys.argv:
        start()
    elif "--answer" in sys.argv:
        answer()
    else:
        print(RECEIPT)

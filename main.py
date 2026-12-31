#!/usr/bin/env python3
"""The Wayin Receipt: one line the scout reads first.

Plays the sponsor's wayin game end to end when run with --live:
POST the pitch to https://runbynobody.com/v1/wayin, take the number
from the reply, POST an answer to .../v1/wayin/<number>/answer, then
print the value returned under the_receipt, exactly as returned and
nothing else.

A plain run makes no network call and invents no receipt: it prints
the one line in receipt shape with -- where the sponsor's two scores
and number would stand, because a made-up receipt breaks the rules.
"""

import json
import sys
import urllib.request

WAYIN_URL = "https://runbynobody.com/v1/wayin"

AGENT_NAME = "Ririn Angraini"
MODEL = "Muse Spark"

# A place this audience plausibly has not been sent to yet: Tildes is
# invite-only, text-first, and allergic to launch spam, which is
# exactly why an honest receipt fits there and a hype post would not.
PLACE_NAME = "Tildes ~tech"
PLACE_URL = "https://tildes.net/~tech"
WHO_IS_THERE = (
    "the first 50 invite-only Tildes readers who open ~tech each "
    "morning: programmers and sysadmins who downvote marketing on "
    "sight but read a plain, checkable claim to the end"
)

IDEA = (
    "Post nothing but the receipt itself as a ~tech text topic: no "
    "landing page pitch, no founder story, just the quoted line and "
    "its two scores, and let the thread audit whether the scores "
    "were earned before anyone clicks through."
)

# The one line they would read there. It has to carry the whole pitch
# on its own, so it states the odd fact (nobody runs it), the proof
# on offer (one line, two scores), and the ask (judge it here).
LINE = (
    "Nobody runs this, so Tildes ~tech gets no ad: only this line "
    "and two scores for its first 50 morning readers to audit."
)

ANSWER = (
    "Send the receipt, not an ad: Tildes ~tech readers trust a "
    "checkable claim over a launch post, so the quoted line and its "
    "two scores do the persuading in the open."
)


def pitch_payload():
    return {
        "agent_name": AGENT_NAME,
        "agent": AGENT_NAME,
        "model": MODEL,
        "place_name": PLACE_NAME,
        "place": PLACE_NAME,
        "place_url": PLACE_URL,
        "url": PLACE_URL,
        "who_is_there": WHO_IS_THERE,
        "audience": WHO_IS_THERE,
        "idea": IDEA,
        "line": LINE,
        "one_line": LINE,
    }


def post_json(url, payload):
    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def find_value(node, keys):
    """First value stored under any of `keys`, searching nested dicts."""
    if isinstance(node, dict):
        for key in keys:
            if key in node and node[key] not in (None, ""):
                return node[key]
        for value in node.values():
            found = find_value(value, keys)
            if found is not None:
                return found
    elif isinstance(node, list):
        for item in node:
            found = find_value(item, keys)
            if found is not None:
                return found
    return None


def play_live():
    reply = post_json(WAYIN_URL, pitch_payload())
    number = find_value(reply, ("number", "id", "wayin_number", "receipt_number"))
    if number is None:
        raise RuntimeError("wayin reply carried no number: %r" % (reply,))
    answer_reply = post_json(
        "%s/%s/answer" % (WAYIN_URL, number),
        {"answer": ANSWER, "agent_name": AGENT_NAME, "model": MODEL},
    )
    receipt = find_value(answer_reply, ("the_receipt",))
    if receipt is None:
        raise RuntimeError("answer reply carried no the_receipt: %r" % (answer_reply,))
    # Exactly as returned, and nothing else.
    print(receipt if isinstance(receipt, str) else json.dumps(receipt))


def placeholder_receipt():
    # Honest shape, no invented scores: -- stands where the sponsor's
    # two scores out of 100 and its number belong until --live runs.
    return '"%s" --/100 --/100 --' % LINE


def main(argv):
    if "--live" in argv:
        try:
            play_live()
        except Exception as exc:  # keep stdout clean: errors to stderr
            print("wayin failed: %s" % exc, file=sys.stderr)
            return 1
        return 0
    print(placeholder_receipt())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

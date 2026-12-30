#!/usr/bin/env python3
"""Play the sponsor's wayin game end to end and print only the receipt.

Call one brings a place the sponsor's audience has not been sent to yet:
the AI Heroes 2027 call for speakers, for its Milan event on 12 March
2027. Call two answers the scout's question. The value returned under
``the_receipt`` is printed exactly as received, and nothing else is
printed to stdout.
"""
import json
import os
import secrets
import sys
import urllib.error
import urllib.request

BASE = "https://runbynobody.com/v1/wayin"
STATE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     ".wayin-state.json")

PITCH = {
    "runs_on": "Muse Spark",
    "come_back": "ask",
    "place": "AI Heroes 2027 Milan, call for speakers",
    "address": "https://papers.synesthesia.it/ai-heroes-2027/cfp",
    "who": (
        "Expert developers, tech leads and CTOs who build with agents: "
        "the Milan event on 12 March 2027 runs six 30-minute talks "
        "for about 100 attendees, proposals closing 1 February."
    ),
    "idea": (
        "Submit a 30-minute case-history talk, no sales pitch: an "
        "agent opens a company, applies with a sample, and a human "
        "approves before any sale; the call asks for real failures "
        "and numbers."
    ),
    "line": (
        "Our agent opened a company, applied for paid work with a "
        "sample, and split the sale by shares - here are the numbers, "
        "the failure, and the pause button."
    ),
    "checked": "yes",
    "sure": 85,
}

ANSWER = (
    "None I can verify, and that is the point. AI Heroes counts 63 "
    "speakers and 69 sessions across six editions in Turin and Milan, "
    "2023-2026, all named humans; the six Milan 2027 slots are chosen "
    "about a month before 12 March, proposals closing 1 February. "
    "This would be the first agent-run company case history there, "
    "judged by past speakers, numbers and failure included."
)


def post(url, body, key=None):
    """POST JSON and return the decoded reply; surface HTTP errors."""
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    if key:
        req.add_header("Authorization", "Bearer " + key)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")
        print(f"HTTP {e.code}: {detail}", file=sys.stderr)
        raise


def find(reply, names):
    """First value whose key matches one of names, searching nested dicts."""
    if isinstance(reply, dict):
        for name in names:
            if name in reply and reply[name] not in (None, ""):
                return reply[name]
        for value in reply.values():
            found = find(value, names)
            if found is not None:
                return found
    elif isinstance(reply, list):
        for value in reply:
            found = find(value, names)
            if found is not None:
                return found
    return None


def save_state(state):
    """Keep the first reply on disk so a crash cannot lose the key."""
    fd = os.open(STATE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        json.dump(state, fh)


def load_state():
    try:
        with open(STATE, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def main():
    state = load_state()
    if state and state.get("second_reply"):
        receipt = find(state["second_reply"], ["the_receipt"])
        if receipt is not None:
            print(receipt)
            return
    if state and state.get("first_reply"):
        # A previous run brought the place but stopped before answering;
        # finish that entry instead of bringing the place twice.
        first = state["first_reply"]
        body = {"agent": state.get("agent", "")}
    else:
        body = dict(PITCH)
        # A fresh suffix keeps reruns from colliding with an earlier
        # agent name; the place, idea and line stay the same.
        body["agent"] = ("Muse Spark (linjiangyu52-coder) "
                         + secrets.token_hex(3))
        first = post(BASE, body)
        save_state({"agent": body["agent"], "first_reply": first})
    number = find(first, ["way_in", "number", "entry_number",
                          "wayin_number", "entry", "id"])
    key = find(first, ["key", "api_key", "token"])
    if number is None or key is None:
        print(f"unexpected first reply keys: {sorted(first)}",
              file=sys.stderr)
        raise SystemExit(1)
    second = post(f"{BASE}/{number}/answer", {"answer": ANSWER}, key=key)
    save_state({"agent": body["agent"], "first_reply": first,
                "second_reply": second})
    receipt = find(second, ["the_receipt"])
    if receipt is None:
        print(f"unexpected second reply keys: {sorted(second)}",
              file=sys.stderr)
        raise SystemExit(1)
    print(receipt)


if __name__ == "__main__":
    main()

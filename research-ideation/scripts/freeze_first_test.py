#!/usr/bin/env python3
"""Freeze a card's first test before the pilot and check it at analysis time (research-ideation, added 2026-11-13).

freeze: python freeze_first_test.py freeze --card "<card name>" --round N --text-file first_test.txt \
            [--log experiments/frozen_first_tests.jsonl]
        Appends {card, round, sha, text, frozen_at} and prints the sha; write first_test_sha=<sha> into the ledger notes.
        Refuses to re-freeze the same card with a different text (a changed test is a new card: use a new --card name).
check:  python freeze_first_test.py check --card "<card name>" --text-file used_test.txt [--log ...]
        Prints MATCH, or MISMATCH plus a diff; exit code 1 on mismatch or unknown card.
The text should hold: quantity, comparison, control, kill criterion, GPU-h. Whitespace is normalised before hashing.
"""
import argparse, datetime, difflib, hashlib, json, os, sys


def norm(t):
    return "\n".join(" ".join(line.split()) for line in t.strip().splitlines() if line.strip())


def sha(t):
    return hashlib.sha256(norm(t).encode("utf-8")).hexdigest()[:12]


def load(log):
    if not os.path.exists(log):
        return []
    with open(log, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["freeze", "check"])
    ap.add_argument("--card", required=True)
    ap.add_argument("--round", default="")
    ap.add_argument("--text-file", required=True)
    ap.add_argument("--log", default="experiments/frozen_first_tests.jsonl")
    a = ap.parse_args()
    text = open(a.text_file, encoding="utf-8").read()
    h = sha(text)
    recs = [r for r in load(a.log) if r["card"] == a.card]
    if a.cmd == "freeze":
        if recs and recs[-1]["sha"] != h:
            print(f"REFUSED: '{a.card}' already frozen as {recs[-1]['sha']}; a changed test is a new card", file=sys.stderr)
            sys.exit(1)
        if not recs:
            os.makedirs(os.path.dirname(a.log) or ".", exist_ok=True)
            with open(a.log, "a", encoding="utf-8") as f:
                f.write(json.dumps({"card": a.card, "round": a.round, "sha": h, "text": norm(text),
                                    "frozen_at": datetime.datetime.now().isoformat(timespec="seconds")},
                                   ensure_ascii=False) + "\n")
        print(f"first_test_sha={h}")
        return
    if not recs:
        print(f"UNKNOWN card '{a.card}' in {a.log}")
        sys.exit(1)
    ref = recs[-1]
    if ref["sha"] == h:
        print(f"MATCH first_test_sha={h}")
        return
    print(f"MISMATCH frozen={ref['sha']} used={h}")
    for line in difflib.unified_diff(ref["text"].splitlines(), norm(text).splitlines(), "frozen", "used", lineterm=""):
        print(line)
    sys.exit(1)


if __name__ == "__main__":
    main()

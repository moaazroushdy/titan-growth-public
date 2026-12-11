#!/usr/bin/env python3
"""Lint a TITAN growth answer against the output contract.

Usage:
    python3 scripts/check_answer.py /tmp/titan/<slug>/answer.md

Checks the things that actually go wrong: no decision in the first line, a
lecture instead of a decision, no sources, more than three things to do today,
celebrity cosplay, and unlabelled numbers.

Exit code 0 when every check passes, 1 when any check fails.
"""
import argparse
import re
import sys

REQUIRED_SECTIONS = [
    # Each entry: any one of these labels satisfies the check. The skill answers
    # in the language the question was asked in, so the labels are bilingual.
    ("DECISION", "القرار"),
    ("DEBATE", "المناظرة"),
    ("REAL DISAGREEMENT", "DISAGREEMENT", "الخلاف الحقيقي"),
    ("JUDGE", "القاضي"),
    ("WHAT",),
    ("WHY",),
    ("HOW",),
    ("HOW MUCH",),
    ("HOW SOON",),
    ("TODAY", "النهاردة"),
    ("FLIP", "يقلب القرار"),
]

# Phrases that mean the answer is speaking as a named person instead of
# arguing a published principle.
COSPLAY = [
    r"\bas hormozi\b",
    r"\bas gary\b",
    r"\bi am hormozi\b",
    r"\bhormozi told me\b",
    r"\bgary vee says? i\b",
]


def check(path):
    with open(path, encoding="utf-8") as handle:
        text = handle.read()

    problems = []
    notes = []

    for labels in REQUIRED_SECTIONS:
        if not any(label in text for label in labels):
            problems.append(f"missing section: {labels[0]}")

    lines = [line.strip() for line in text.splitlines() if line.strip()]
    body = [line for line in lines if not line.startswith("#")]
    if body:
        first = body[0]
        if not ("DECISION" in first or "القرار" in first):
            problems.append("the decision is not the first line of the answer")
        elif len(re.findall(r"[.!?؟]\s", first)) > 1:
            problems.append("the decision line reads like a paragraph; make it one sentence")

    if not re.search(r"https?://", text):
        problems.append("no source link anywhere in the answer")

    # Today block: at most three numbered steps.
    today = re.search(r"(?:النهاردة|TODAY)(.*?)(?:\n\s*\n|🔁|FLIP|$)", text, re.S)
    if today:
        steps = re.findall(r"^\s*\d+\.", today.group(1), re.M)
        if len(steps) > 3:
            problems.append(f"today block has {len(steps)} steps; the contract allows 3")
        if not steps:
            problems.append("today block has no numbered steps")
    else:
        problems.append("today block not found")

    lowered = text.lower()
    for pattern in COSPLAY:
        if re.search(pattern, lowered):
            problems.append(f"speaks as a named person: /{pattern}/")

    # Unlabelled assumptions: a projection without "افتراض" nearby is suspicious.
    if re.search(r"(متوقع|هتكسب|المتوقع|projected|expected)", text) and not ("افتراض" in text or "ASSUMPTION" in text):
        notes.append("projection language with no labelled assumptions")

    # A debate with fewer than three seats is not a panel.
    seats = len(re.findall(r"^\s*-\s*\*\*", text, re.M))
    if "المناظرة" in text and seats < 3:
        notes.append("fewer than three debater lines found; confirm three seats argued")

    # Length: the whole answer should stay readable on a phone.
    words = len(text.split())
    if words > 900:
        notes.append(f"answer is {words} words; the contract aims for under ~700")

    return problems, notes


def main():
    parser = argparse.ArgumentParser(description="Lint a TITAN answer.")
    parser.add_argument("path")
    args = parser.parse_args()

    problems, notes = check(args.path)
    for note in notes:
        print(f"note: {note}")
    for problem in problems:
        print(f"FAIL: {problem}")
    if problems:
        print(f"\n{len(problems)} problem(s). Fix before sending.")
        return 1
    print("PASS: the answer follows the output contract.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

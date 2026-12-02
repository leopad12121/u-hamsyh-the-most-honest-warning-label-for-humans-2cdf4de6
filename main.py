#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry.

One program, one job: put the warning label into the output file the
harness grades. The label itself lives in LABEL; the rest of this file
is plumbing that proves the line fits the gate before writing it, so a
bad line fails loudly here instead of silently at grading time.

Stdlib only, deterministic, no network. Run with:
    python3 main.py
which writes entry.txt under $MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

LABEL = "WARNING: Contents will replay an embarrassing moment from 2009 at 3 a.m. No off switch included."

GATE = {
    "min_chars": 1,
    "max_chars": 180,
    "max_words": 25,
    "out_name": "entry.txt",
}


def check_line(text):
    """Return a list of gate violations; empty means the line passes."""
    problems = []
    if not text.strip():
        problems.append("line is blank")
    if not GATE["min_chars"] <= len(text) <= GATE["max_chars"]:
        problems.append("line is %d chars, gate allows 1-180" % len(text))
    if len(text.split()) > GATE["max_words"]:
        problems.append("line is %d words, gate allows at most 25" % len(text.split()))
    if text != text.strip() or "\n" in text or "\r" in text:
        problems.append("line must be one clean line with no line breaks")
    return problems


def write_entry(text, out_dir):
    """Write the line to <out_dir>/entry.txt and return the path."""
    target = Path(out_dir) / GATE["out_name"]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    round_trip = target.read_text(encoding="utf-8")
    if round_trip != text:
        raise SystemExit(
            "write verification failed: %s read back %r, expected %r"
            % (target, round_trip, text)
        )
    return target


def run():
    faults = check_line(LABEL)
    if faults:
        raise SystemExit("gate check failed: " + "; ".join(faults))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LABEL, out_dir)


if __name__ == "__main__":
    run()

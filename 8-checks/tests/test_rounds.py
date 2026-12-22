#!/usr/bin/env python3
"""The check script's reading of rounds, tried on three layouts from running projects.

    python3 8-checks/tests/test_rounds.py

Prints one line per layout. Exit code 1 if any is read wrongly.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(HERE))
import check_project as c  # noqa: E402

CASES = [
    # file, the round each question should be read as, the rounds found
    ("round-in-brackets.md", {"Q43": 36, "Q12": None}, [36]),
    ("older-under-plain-heading.md", {"Q50": 37, "Q21": None, "Q22": None}, [37]),
    ("round-over-sections.md", {"Q7": 9, "Q8": 9, "Q5": 8}, [9, 8]),
]

failed = 0
for name, want, want_rounds in CASES:
    questions, rounds = c.parse_questions(os.path.join(HERE, name))
    got = {q["id"]: q["round"] for q in questions}
    ok = got == want and rounds == want_rounds
    failed += not ok
    print(("ok    " if ok else "FAIL  ") + name + ("" if ok else f": read {got} in rounds {rounds}, wanted {want} in {want_rounds}"))
sys.exit(1 if failed else 0)

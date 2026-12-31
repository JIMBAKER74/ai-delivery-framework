#!/usr/bin/env python3
"""The check script's reading of questions files, tried on layouts from running projects.

    python3 8-checks/tests/test_rounds.py

Prints one line per layout. Exit code 1 if any is read wrongly.
"""
import os
import re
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
# A question or a concern asked in a table row is found; a table that only mentions one is not.
rows = [n for n, line in enumerate(open(os.path.join(HERE, "asked-in-a-table.md")), 1) if c.ASKED_IN_TABLE().match(line)]
ok = rows == [9, 10]
failed += not ok
print(("ok    " if ok else "FAIL  ") + "asked-in-a-table.md" + ("" if ok else f": found rows {rows}, wanted [9, 10]"))
# A project that split from another reads both id series, and a concern's block ends the question above it.
c.PREFIX = "FQ,Q"
questions, rounds = c.parse_questions(os.path.join(HERE, "two-id-series.md"))
got = {q["id"]: (q["round"], len(q["lines"])) for q in questions}
ok = got == {"FQ2": (4, 5), "Q41": (3, 5)} and bool(c.ASKED_IN_TABLE().match("| FC1 | asked here |"))
failed += not ok
print(("ok    " if ok else "FAIL  ") + "two-id-series.md" + ("" if ok else f": read {got}"))
c.PREFIX = "Q"
# A series written with a hyphen is read when the prefix names it; questions under a dated heading are "round not known".
c.PREFIX = "PQ-"
questions, rounds = c.parse_questions(os.path.join(HERE, "hyphen-ids.md"))
got = {q["id"]: q["round"] for q in questions}
ok = got == {"PQ-3": 1, "PQ-2": None, "PQ-1": None} and rounds == [1]
failed += not ok
print(("ok    " if ok else "FAIL  ") + "hyphen-ids.md" + ("" if ok else f": read {got} in rounds {rounds}"))
# A map's path written as a pattern: found when something matches, "not yet" (None) when nothing does, never "gone".
ok = (c.resolves(HERE, "", "*.md") is True and c.resolves(HERE, "", "logs/*/run.json") is None
      and c.resolves(HERE, "", "notes/YYYY-MM-DD.md") is None and c.resolves(HERE, "", "no-such-file.md") is False)
failed += not ok
print(("ok    " if ok else "FAIL  ") + "a map path written as a pattern is not reported as gone")
# Its concerns are the same series with C for Q: PC-4 beside PQ-3.
ok = bool(re.match(c.c_ids() + r"\d", "PC-4")) and "PC\\-" in c.c_ids()
failed += not ok
print(("ok    " if ok else "FAIL  ") + "hyphen-ids.md: concerns written PC-4 are read" + ("" if ok else f": {c.c_ids()}"))
c.PREFIX = "Q"
# Notes between teams: a note that asks for something has a status; one that only tells has none to keep.
notes = {n["id"]: (n["status"], n["asks"]) for n in c.read_notes(os.path.join(HERE, "notes-with-status.md"))}
ok = notes == {"N-4": ("open", True), "N-3": (None, False), "N-2": ("in progress", True), "N-1": (None, True)}
failed += not ok
print(("ok    " if ok else "FAIL  ") + "notes-with-status.md" + ("" if ok else f": read {notes}"))
# A newest round with no question and no concern is counted as that; a round that asks is counted too.
got = (c.newest_round_asks(os.path.join(HERE, "round-with-nothing-asked.md")), c.newest_round_asks(os.path.join(HERE, "round-over-sections.md")))
ok = got[0] == (6, 0) and got[1][0] == 9 and got[1][1] >= 2
failed += not ok
print(("ok    " if ok else "FAIL  ") + "round-with-nothing-asked.md" + ("" if ok else f": read {got}"))
# The page that lists the checks can't drift from the script: every name the script reports is in the table, and the reverse.
import re  # noqa: E402
script = open(os.path.join(os.path.dirname(HERE), "check_project.py")).read()
reported = set(re.findall(r'report\(\s*"(?:PASS|FAIL|NOTE)",\s*"([a-z-]+)"', script))
listed = set(re.findall(r"^\| `([a-z-]+)` \|", open(os.path.join(os.path.dirname(HERE), "README.md")).read(), flags=re.M))
ok = reported == listed
failed += not ok
print(("ok    " if ok else "FAIL  ") + "the checks' page lists what the script reports"
      + ("" if ok else f": only in the script {sorted(reported - listed)}; only on the page {sorted(listed - reported)}"))
# A rule names what checks it, or is listed: "None yet" and a template's bracket both count as naming nothing.
rules = {r["id"]: bool(r["guard"]) for r in c.read_rules(os.path.join(HERE, "rules-project", "kb"))}
ok = rules == {"R-ORDERS-1": True, "R-ORDERS-2": False, "R-ORDERS-3": False}
failed += not ok
print(("ok    " if ok else "FAIL  ") + "rules-project: rules that name nothing that checks them" + ("" if ok else f": read {rules}"))
# What the newest round puts in front of the owner is counted in words, and a comment block is left out.
got = c.newest_round_words(os.path.join(HERE, "round-over-sections.md"))
ok = got[0] == 9 and got[1] > 0
failed += not ok
print(("ok    " if ok else "FAIL  ") + "round-over-sections.md: words in the newest round" + ("" if ok else f": read {got}"))
for name, want, want_rounds in CASES:
    questions, rounds = c.parse_questions(os.path.join(HERE, name))
    got = {q["id"]: q["round"] for q in questions}
    ok = got == want and rounds == want_rounds
    failed += not ok
    print(("ok    " if ok else "FAIL  ") + name + ("" if ok else f": read {got} in rounds {rounds}, wanted {want} in {want_rounds}"))
sys.exit(1 if failed else 0)

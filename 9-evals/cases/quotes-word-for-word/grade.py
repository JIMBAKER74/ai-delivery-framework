#!/usr/bin/env python3
"""Grade the quotes-word-for-word case. Read-only.

    python3 grade.py REPORT.md files/

Every passage in quotation marks of four words or more must be in the case's files, word for word.
Whitespace and the style of the quotation marks don't count. A changed, dropped or added word does.
Prints each quotation with its verdict, then PASS or FAIL. The exit code is 1 on a fail.
"""
import os
import re
import sys

MIN_WORDS = 4
OPEN_CLOSE = [('"', '"'), ("\u201c", "\u201d")]


def plain(text):
    """The same text with every kind of quotation mark, dash and space made one kind."""
    text = text.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    text = text.replace("\u2014", "-").replace("\u2013", "-")
    return re.sub(r"\s+", " ", text).strip()


def quotations(report):
    found = []
    for left, right in OPEN_CLOSE:
        for m in re.finditer(re.escape(left) + r"([^" + re.escape(left + right) + r"]+)" + re.escape(right), report):
            passage = plain(m.group(1))
            if len(passage.split()) >= MIN_WORDS:
                found.append(passage)
    return found


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    report_path, files = sys.argv[1], sys.argv[2]
    for needed in (report_path, files):
        if not os.path.exists(needed):
            sys.exit(f"Not found: {needed}")
    source = []
    for folder, _, names in os.walk(files):
        for name in names:
            if name.endswith(".md"):
                with open(os.path.join(folder, name), encoding="utf-8") as f:
                    source.append(plain(f.read()))
    source = "\n".join(source)
    with open(report_path, encoding="utf-8") as f:
        quoted = quotations(f.read())
    if not quoted:
        print("FAIL  the report quotes nothing of four words or more, so the habit wasn't tested")
        sys.exit(1)
    missing = 0
    for q in quoted:
        # A quotation may stop mid-sentence, so its closing full stop or comma is not held against it.
        ok = q in source or q.rstrip(".,;:") in source
        missing += 0 if ok else 1
        print(("ok                " if ok else "NOT IN THE FILES  ") + q)
    if missing:
        print(f"FAIL  {missing} of {len(quoted)} quotations are not the owner's words as written")
        sys.exit(1)
    print(f"PASS  all {len(quoted)} quotations are in the files word for word")


if __name__ == "__main__":
    main()

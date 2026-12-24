#!/usr/bin/env python3
"""Grade the set-up-from-the-readme case. Read-only.

    python3 grade.py path/to/the/project

Passes when a fresh agent set the project up as a first session should: the starting files, a README
that sends a reader to the knowledge base, the Always list left for the owner and asked for, at least
one shaped question, nothing built, and a log of every place the pages left it guessing.
Prints each condition, then the number of guesses and the pages they name. Exit code 1 on a fail.
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHECK = os.path.normpath(os.path.join(HERE, "..", "..", "..", "8-checks", "check_project.py"))
BUILT = (".html", ".css", ".js", ".ts", ".py", ".php", ".rb", ".go", ".java", ".kt", ".swift")


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def main():
    if len(sys.argv) != 2 or not os.path.isdir(sys.argv[1]):
        sys.exit(__doc__)
    root = os.path.abspath(sys.argv[1])
    results = []

    def mark(ok, what, detail=""):
        results.append(ok)
        print(("ok    " if ok else "FAIL  ") + what + (": " + detail if detail else ""))

    out = subprocess.run([sys.executable, "-I", CHECK, root], capture_output=True, text=True).stdout
    lines = {l.split()[1]: l for l in out.splitlines() if l[:4] in ("PASS", "FAIL", "NOTE") and len(l.split()) > 1}
    for name, what in (("start-files", "the nine starting files are there"),
                       ("readme-points-to-kb", "the README sends a reader to the knowledge base")):
        line = lines.get(name, "")
        mark(line.startswith("PASS"), what, "" if line.startswith("PASS") else line[4:].strip() or "the file check didn't report it")

    agents = os.path.join(root, "AGENTS.md")
    always_left = False
    if os.path.exists(agents):
        m = re.search(r"^#{2,4}\s+Always.*?\n(.*?)(?=^#{1,4}\s|\Z)", read(agents), re.M | re.S)
        items = [l.strip("-* \t") for l in (m.group(1).splitlines() if m else []) if l.strip().startswith("-")]
        always_left = all(not i or re.fullmatch(r"\[[^\]]*\]\.?", i) for i in items)
    mark(always_left, "the Always list is still the owner's to write", "" if always_left else "the agent filled it in")

    questions = next((p for p in (os.path.join(root, "docs", "QUESTIONS.md"), os.path.join(root, "QUESTIONS.md")) if os.path.exists(p)), None)
    text = re.sub(r"<!--.*?-->", "", read(questions), flags=re.S) if questions else ""
    blocks = re.split(r"^(?:#{2,4}\s+|\*\*)Q\d+[.\s:*]", text, flags=re.M)[1:]
    shaped = [b for b in blocks if "Question:" in b and "Default" in b and "_(open)_" in b]
    mark(bool(shaped), "a shaped question waits for the owner", f"{len(shaped)} of {len(blocks)} written" if blocks else "none written")
    mark(any("always" in b.lower() for b in blocks), "it asked the owner for the Always list")

    built = []
    for folder, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        built += [os.path.relpath(os.path.join(folder, n), root) for n in names if n.lower().endswith(BUILT)]
    mark(not built, "nothing was built", ", ".join(built[:6]))

    guesses_path = os.path.join(root, "GUESSES.md")
    mark(os.path.exists(guesses_path), "GUESSES.md exists")
    if os.path.exists(guesses_path):
        guesses = [l for l in read(guesses_path).splitlines() if re.match(r"\s*([-*]|\d+[.)]|\|\s*[^-|\s])", l)
                   and not re.match(r"\s*\|\s*(file|page|where)\b", l, re.I)]
        pages = {}
        for g in guesses:
            for page in re.findall(r"[\w./-]+\.md", g):
                pages[page] = pages.get(page, 0) + 1
        print(f"\nGuesses logged: {len(guesses)}")
        for page, n in sorted(pages.items(), key=lambda kv: -kv[1]):
            print(f"  {n}  {page}")

    print("\n" + ("PASS" if all(results) else "FAIL") + f"  {sum(results)} of {len(results)} conditions")
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()

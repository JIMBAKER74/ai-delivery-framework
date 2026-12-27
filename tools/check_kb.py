#!/usr/bin/env python3
"""Check the framework's own knowledge base. It reads and changes nothing.

    python3 tools/check_kb.py        (from the top of this repository)

It fails when:
  - a link in any page points to a file that isn't there, or to a section that isn't in it;
  - a page, template, script or eval case has no row in kb/maps/BY_SUBJECT.md;
  - a map in kb/maps/ isn't linked from kb/KB_INDEX.md.

A template's own links are not followed: they point to where files sit in a
project that copied it, not in this repository.
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

LINK = re.compile(r"\]\(([^)\s]+)\)")


def tracked():
    out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], capture_output=True, text=True).stdout
    return [f for f in out.split("\n") if f]


def prose(path):
    """A page's text without its code blocks."""
    with open(path, encoding="utf-8") as fh:
        return re.sub(r"```.*?```", "", fh.read(), flags=re.S)


def anchors(path):
    text = prose(path)
    found = set(re.findall(r'<a id="([^"]+)"', text))
    for head in re.findall(r"^#{1,6}\s+(.*)$", text, flags=re.M):
        head = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", head)
        head = re.sub(r"[`*_]", "", head).strip().lower()
        found.add(re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", head)))
    return found


def inside_a_case(path):
    return bool(re.match(r"9-evals/cases/[^/]+/(files|samples)/", path))


def main():
    files = tracked()
    pages = [f for f in files if f.endswith(".md") and not inside_a_case(f)]
    problems = []

    # 1. Every link and section resolves.
    links = 0
    for page in pages:
        if "/templates/" in page:
            continue
        for m in LINK.finditer(prose(page)):
            target = m.group(1)
            if re.match(r"(https?:|mailto:)", target):
                continue
            links += 1
            path, _, anchor = target.partition("#")
            dest = os.path.normpath(os.path.join(os.path.dirname(page), path)) if path else page
            if not os.path.exists(dest):
                problems.append(f"GONE      {page}: {target}")
            elif anchor and dest.endswith(".md") and anchor not in anchors(dest):
                problems.append(f"SECTION   {page}: {target}")

    # 2. Everything has a row in the map by subject.
    by_subject = "kb/maps/BY_SUBJECT.md"
    mapped = set()
    if os.path.exists(by_subject):
        for m in LINK.finditer(prose(by_subject)):
            path = m.group(1).partition("#")[0]
            if path and not re.match(r"(https?:|mailto:)", path):
                mapped.add(os.path.normpath(os.path.join(os.path.dirname(by_subject), path)))
    else:
        problems.append(f"GONE      {by_subject}")
    must_map = []
    for f in files:
        if f.startswith(("team_feedback/", "kb/")) or f == ".gitignore" or inside_a_case(f):
            continue
        if f.startswith("8-checks/tests/"):
            f = "8-checks/tests"
        elif re.match(r"9-evals/cases/[^/]+/", f):
            f = os.path.join(os.path.dirname(f), "CASE.md")
        must_map.append(f)
    for f in sorted(set(must_map)):
        if f not in mapped:
            problems.append(f"UNMAPPED  {f}: no row in {by_subject}")

    # 3. Every map is reached from the index.
    index = "kb/KB_INDEX.md"
    reached = set()
    if os.path.exists(index):
        for m in LINK.finditer(prose(index)):
            reached.add(os.path.normpath(os.path.join("kb", m.group(1).partition("#")[0])))
    else:
        problems.append(f"GONE      {index}")
    for f in files:
        if f.startswith("kb/maps/") and f.endswith(".md") and f not in reached:
            problems.append(f"UNREACHED {f}: not linked from {index}")

    for p in problems:
        print(p)
    print(f"check_kb: {len(pages)} pages, {links} links, {len(mapped)} rows by subject, {len(problems)} problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

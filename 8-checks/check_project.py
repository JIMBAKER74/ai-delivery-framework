#!/usr/bin/env python3
"""Check that a project is keeping the AI Delivery Framework's files. Read-only.

    python3 check_project.py [project_folder] [options]

Options, each optional; without them the usual places are searched:
    --agents PATH       the agent's instruction file      (default: AGENTS.md)
    --questions PATH    a questions file; may be repeated (default: docs/QUESTIONS.md, QUESTIONS.md, or any *QUESTIONS*.md)
    --ledger PATH       the effort ledger                 (default: docs/EFFORT.md, kb/EFFORT.md, EFFORT.md)
    --kb PATH           the knowledge base folder         (default: kb)
    --focus PATH        the focus page                    (default: FOCUS.md in the kb folder)
    --index PATH        the knowledge base's index        (default: KB_INDEX.md in the kb folder)
    --hub PATH          the hub's folder, when this repository is one of several: a starting
                        file kept at the hub counts as found, and the run says which
    --question-prefix X the letter your question numbers start with (default: Q, as in Q12)
    --since-round N     check only questions asked in Round N or later: the round the project
                        took up the framework. Older questions are counted and left alone
    --notes PATH        a notes file between teams; may be repeated (default: docs/notes/*.md, kb/notes/*.md)
    --touching [WORD…]  list the lines of the decisions, the rules, the product page and the agent's
                        instructions that name these words or paths, then stop. With no words, the
                        files changed since the last commit are used

Each check prints PASS, FAIL or NOTE with its name. A NOTE is something to read; it never
fails the run. The exit code is 1 if any check fails. What these checks can't see is in
8-checks/README.md.
"""
import argparse
import fnmatch
import glob
import os
import re
import subprocess
import sys

RESULTS = []
LEDGER_PLACES = ["docs/EFFORT.md", "kb/EFFORT.md", "EFFORT.md"]


def report(level, name, detail=""):
    RESULTS.append((level, name, detail))


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def first_existing(root, candidates):
    for c in candidates:
        p = os.path.join(root, c)
        if os.path.exists(p):
            return p
    return None


def is_placeholder(text):
    """True for a template cell or line that was never filled in."""
    t = text.strip().strip("-*| ").strip()
    return not t or bool(re.fullmatch(r"\[[^\]]*\]\.?", t)) or "[item]" in t


def table_rows(text):
    """Yield (header_cells, row_cells) for every markdown table row."""
    header = None
    for line in text.splitlines():
        if not line.lstrip().startswith("|"):
            header = None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if all(set(c) <= set("-: ") for c in cells):
            continue
        if header is None:
            header = cells
            continue
        yield header, cells


def col(header, *names):
    for i, h in enumerate(header):
        if any(n.lower() in h.lower() for n in names):
            return i
    return None


# ---------------------------------------------------------------- start files
# With a hub, these two are the hub's to keep (adapt/one-team-to-many.md, shape 3). The rest are each repository's own.
HUB_KEEPS = ("PRODUCT.md", "the effort ledger (EFFORT.md)")


def check_start_files(root, agents, questions, ledger, kb, hub=None, focus=None, index=None, own=None):
    missing, at_hub = [], []

    def need(label, found, candidates):
        if found:
            return
        if hub and first_existing(hub, candidates):
            at_hub.append(label)
        else:
            missing.append(label)

    need("the agent's instruction file (AGENTS.md)", agents, ["AGENTS.md"])
    product = ["docs/PRODUCT.md", "PRODUCT.md", "kb/PRODUCT.md"]
    need("PRODUCT.md", first_existing(root, product), product)
    need("a questions file", questions, ["docs/QUESTIONS.md", "QUESTIONS.md"])
    need("the effort ledger (EFFORT.md)", ledger, LEDGER_PLACES)
    given = {"KB_INDEX.md": index, "FOCUS.md": focus}
    given.update(own or {})
    for name in ["KB_INDEX.md", "FOCUS.md", "DECISIONS.md", "LESSONS.md", "ASSUMPTIONS.md"]:
        found = given.get(name) or (kb and first_existing(kb, [name, name.lower()])) or \
            first_existing(root, [name, "docs/" + name])
        need("kb/" + name, found, ["kb/" + name, "kb/" + name.lower(), name, "docs/" + name])
    hub_part = ("; kept at the hub: " + ", ".join(at_hub)) if at_hub else ""
    if missing:
        report("FAIL", "start-files", "missing: " + "; ".join(missing) + hub_part)
    elif at_hub:
        report("PASS", "start-files", f"all nine: {9 - len(at_hub)} here" + hub_part)
        borrowed = [x for x in at_hub if x not in HUB_KEEPS]
        if borrowed:
            report("NOTE", "start-files-at-hub", "counted at the hub, though a repository opened alone needs its own: "
                   + ", ".join(borrowed) + ". If this repository keeps them under other names, say where "
                   "(--decisions, --lessons, --assumptions, --focus, --index)")
    else:
        report("PASS", "start-files", "all nine are here")


# ---------------------------------------------------------------- the README sends a reader to the kb
def check_readme(root, kb, index):
    readme = first_existing(root, ["README.md", "readme.md", "README"])
    if not readme:
        report("FAIL", "readme-points-to-kb", "no README.md at the top: a person or an agent opening the folder has nowhere to start")
        return
    text = read(readme)
    names = {"KB_INDEX.md"}
    if index:
        names.add(os.path.basename(index))
    if kb:
        names.add(os.path.relpath(kb, root).replace(os.sep, "/") + "/")
    if any(n in text for n in names):
        report("PASS", "readme-points-to-kb", "the README sends a reader to the knowledge base")
    else:
        report("FAIL", "readme-points-to-kb", "the README doesn't name the knowledge base (" + " or ".join(sorted(names)) + "): add the 'Start here' lines")


# ---------------------------------------------------------------- agent file
def check_agent_file(agents):
    if not agents:
        return
    text = read(agents)
    lines = text.splitlines()
    problems = []
    m = re.search(r"^(Framework|Method):.*$", text, re.M)
    if not m:
        problems.append("no 'Framework:' (or 'Method:') line naming the version it was set up from")
    elif "[" in m.group(0):
        problems.append("the 'Framework:' line still has the template's brackets")
    # "Always" may be a section of its own or sit under "Ground rules", a level down.
    always = re.search(r"^#{2,4}\s+Always.*?\n(.*?)(?=^#{1,4}\s|\Z)", text, re.M | re.S)
    if not always:
        problems.append("no 'Always' section")
    else:
        items = [l for l in always.group(1).splitlines() if l.strip().startswith("-")]
        if not [l for l in items if not is_placeholder(l)]:
            problems.append("the 'Always' list is empty: the owner writes it on day one")
    if problems:
        report("FAIL", "agent-file-is-a-map", "; ".join(problems))
    else:
        report("PASS", "agent-file-is-a-map", f"version named, Always list written; {len(lines)} lines long")
    # When the project was last read against the framework. A note: the owner sets how often.
    # The line may be wrapped: read to the next blank line.
    para = re.search(r"^(?:Framework|Method):.*?(?=\n[ \t]*\n|\Z)", text, re.M | re.S)
    checked = re.search(r"Last\s+(?:read|checked)\s+against\s+the\s+framework:\s*(.*)", para.group(0), re.I | re.S) if para else None
    said = " ".join(checked.group(1).split()).rstrip(".") if checked else ""
    if said and "[" not in said and not said.lower().startswith("not yet"):
        report("NOTE", "framework-checked", f"last read against the framework: {said}")
    else:
        report("NOTE", "framework-checked", "this project hasn't been read against the framework since it was set up, or its "
               "'Framework:' line doesn't say when: do it at a gate, when the project grows, or on the cadence the owner sets")


# ---------------------------------------------------------------- questions
PREFIX = "Q"  # what question numbers start with; --question-prefix changes it ("FQ,Q" for two)


def q_ids():
    """The prefixes as a pattern. 'FQ,Q' reads both FQ12 and Q12."""
    return "(?:" + "|".join(re.escape(p) for p in sorted(set(PREFIX.split(",")), key=len, reverse=True) if p) + ")"


def c_ids():
    """Concerns: 'C', and the twin of each question prefix that ends in Q (FQ has FC, MQ has MC, PQ- has PC-)."""
    twins = {p[:-1] + "C" for p in PREFIX.split(",") if p.endswith("Q")} | {"C"}
    twins |= {p[:-2] + "C-" for p in PREFIX.split(",") if p.endswith("Q-")}
    return "(?:" + "|".join(re.escape(p) for p in sorted(twins, key=len, reverse=True)) + ")"


def q_head():
    return re.compile(r"^(?:#{2,4}\s+|\*\*)(" + q_ids() + r"\d+)[.\s:*]")


def any_head():
    return re.compile(r"^(?:#{1,4}\s+\S|\*\*(?:" + q_ids() + "|" + c_ids() + r")\d+[.\s:*])")


def ASKED_IN_TABLE():
    """A table row whose first cell is a question's or a concern's own id: it is being asked there."""
    return re.compile(r"^\|\s*\**(?:" + q_ids() + "|" + c_ids() + r")\d+\**\s*\|")


# Three figures this script needs and no project's owner set. Each is a setting, with the value
# the script has always used as its default: --empty-start-lines, --stale-hours, --lessons-checked.
SETTINGS = {"empty_start_lines": 20, "stale_hours": 6.0, "lessons_checked": 10}


def long_enough(text):
    """True when a file holds enough that reading nothing from it is a fault, not an empty start."""
    return len([l for l in text.splitlines() if l.strip()]) > SETTINGS["empty_start_lines"]
# A round is named by a heading of the first three levels that has "Round N" anywhere in it:
# "## Round 12" and "## New questions (Round 12)" both do. The round lasts until the next heading
# at that level or above. One with no round number ends it: what follows is "round not known".
ROUND_HEAD = re.compile(r"^(#{1,3})\s+(?:.*?\b)?Round\s+(\d+)", re.I)
HEADING = re.compile(r"^(#{1,6})\s+\S")


def line_rounds(lines, is_question):
    """The round each line is in (None where it isn't known), and the round numbers in order."""
    per_line, rounds, current, level = [], [], None, None
    for line in lines:
        if not is_question(line):
            r, h = ROUND_HEAD.match(line), HEADING.match(line)
            if r:
                current, level = int(r.group(2)), len(r.group(1))
                rounds.append(current)
            elif h and level is not None and len(h.group(1)) <= level:
                current = None
        per_line.append(current)
    return per_line, rounds
RESPONSE = re.compile(r"^\*\*Response:\**\s*(.*)$")
WRONG_MARKERS = re.compile(r"^\*\*(Answer|Reponse|Responce|Reply|Response\*\*:|Resp)\b", re.I)


def parse_questions(path):
    """Return (questions, round_numbers). Each question: id, round, block lines."""
    text = re.sub(r"<!--.*?-->", "", read(path), flags=re.S)
    questions, rounds, current_round, block = [], [], None, None
    Q_HEAD, ANY_HEAD = q_head(), any_head()
    lines = text.splitlines()
    per_line, rounds = line_rounds(lines, Q_HEAD.match)
    for line, current_round in zip(lines, per_line):
        q = Q_HEAD.match(line)
        if q:
            block = {"id": q.group(1), "round": current_round, "lines": [line]}
            questions.append(block)
            continue
        if ANY_HEAD.match(line) or line.strip() == "---":
            block = None
            continue
        if block is not None:
            block["lines"].append(line)
    return questions, rounds


def response_state(block):
    """'open', 'answered', or 'unmarked' (a bare marker with nothing after it); and how many markers."""
    lines = block["lines"]
    idx = [i for i, l in enumerate(lines) if RESPONSE.match(l)]
    if not idx:
        return "none", 0
    i = idx[0]
    after = RESPONSE.match(lines[i]).group(1).strip().strip("*").strip()
    rest = " ".join(l.strip() for l in lines[i + 1:] if l.strip())
    if after.startswith("_(open)_"):
        return "open", len(idx)
    if after.startswith("_(obsolete"):
        return "answered", len(idx)
    if after or (rest and not rest.startswith("**Round")):
        return "answered", len(idx)
    if rest.startswith("**Round"):
        return "answered", len(idx)
    return "unmarked", len(idx)


def newest_round_asks(path):
    """The newest round in a questions file, and how many questions and concerns it raises. (None, 0) with no rounds."""
    lines = read(path).splitlines()
    per_line, rounds = line_rounds(lines, q_head().match)
    if not rounds:
        return None, 0
    newest = max(rounds)
    head = re.compile(r"^(?:#{2,4}\s+|\*\*)(?:" + q_ids() + "|" + c_ids() + r")\d+[.\s:*]")
    return newest, sum(1 for line, r in zip(lines, per_line) if r == newest and head.match(line))


def newest_round_words(path):
    """The newest round in a questions file, and how many words its part of the file holds. (None, 0) with no rounds."""
    lines = re.sub(r"<!--.*?-->", "", read(path), flags=re.S).splitlines()
    per_line, rounds = line_rounds(lines, q_head().match)
    if not rounds:
        return None, 0
    newest = max(rounds)
    return newest, sum(len(line.split()) for line, r in zip(lines, per_line) if r == newest)


def check_questions(root, questions, since=None):
    if not questions:
        return
    # A round that asks nothing and raises no concern. Never a failure: finished work may have nothing to ask.
    # On unfinished work it is the sign that an agent has stopped comparing what it does with the rules.
    asks = [(n, k) for n, k in (newest_round_asks(p) for p in questions) if n is not None]
    if asks:
        newest = max(n for n, _ in asks)
        if sum(k for n, k in asks if n == newest) == 0:
            report("NOTE", "newest-round-asks", f"Round {newest} asks no question and raises no concern. If its work isn't "
                   "finished, ask what was assumed and decided, and whether the rules for its domain were read")
    # What the newest round puts in front of the owner, counted in words. Never a failure and no
    # figure is too many by rule: the owner sees the number and says when it is.
    reading = [newest_round_words(p) for p in questions]
    reading = [(n, w) for n, w in reading if n is not None]
    if reading:
        newest = max(n for n, _ in reading)
        words = sum(w for n, w in reading if n == newest)
        report("NOTE", "owner-reading", f"Round {newest} puts about {words} words in front of the owner in the questions "
               "file(s). No number is too many by rule: the owner says when it is")
    total = unshaped = older = 0
    unshaped_ids, marker_problems, open_now, unmarked, unread, in_table = [], [], [], [], [], []
    for path in questions:
        rel = os.path.relpath(path, root)
        qs, rounds = parse_questions(path)
        raw = read(path)
        if not qs and long_enough(raw):
            unread.append(rel)
        in_table += [f"{rel}:{n}" for n, (line, r) in enumerate(zip(raw.splitlines(), line_rounds(raw.splitlines(), q_head().match)[0]), 1)
                     if ASKED_IN_TABLE().match(line) and (since is None or (r is not None and r >= since))]
        raw_lines = raw.splitlines()
        raw_rounds, _ = line_rounds(raw_lines, q_head().match)
        for n, (line, line_round) in enumerate(zip(raw_lines, raw_rounds), 1):
            if since is not None and (line_round is None or line_round < since):
                continue
            if WRONG_MARKERS.match(line):
                marker_problems.append(f"{rel}:{n} '{line.strip()[:30]}'")
        for q in qs:
            if since is not None and (q["round"] is None or q["round"] < since):
                older += 1
                continue
            total += 1
            state, count = response_state(q)
            body = "\n".join(q["lines"])
            if count == 0:
                marker_problems.append(f"{rel} {q['id']}: no **Response:** line")
            elif count > 1:
                marker_problems.append(f"{rel} {q['id']}: {count} **Response:** lines")
            if state == "unmarked":
                unmarked.append(f"{rel} {q['id']}")
            if state in ("open", "unmarked"):
                if "Question:" not in body or "Default" not in body:
                    unshaped += 1
                    unshaped_ids.append(f"{rel} {q['id']}")
                open_now.append((q["id"], q["round"]))
    if unread:
        report("FAIL", "questions-shaped",
               "could not read any question in " + ", ".join(unread) + f': it looks for headings like "### {PREFIX}12." or '
               f'"**{PREFIX}12. ". If yours start with other letters, name them with --question-prefix (two as "FQ,Q")')
        if total == 0:
            return
    if older:
        report("NOTE", "questions-before-adoption", f"{older} question(s) from before Round {since}, or under a heading "
               "with no round number, were counted and not checked")
    if total == 0:
        report("NOTE", "questions-shaped", "no questions yet" if not older else f"no questions yet from Round {since} on")
        return
    if unshaped_ids:
        report("FAIL", "questions-shaped",
               f"{unshaped} open question(s) lack a 'Question:' line or a default: " + ", ".join(unshaped_ids[:12]))
    else:
        report("PASS", "questions-shaped", f"every open question of {total} has a 'Question:' line and a default")
    if marker_problems:
        report("FAIL", "one-answer-marker", "; ".join(marker_problems[:12]))
    else:
        # An answer written inside the label's bold marks is read here, and a search for **Response:** misses it.
        inside = sum(1 for path in questions for l in read(path).splitlines()
                     if re.match(r"^\*\*Response:(?!\*\*)\s*\S", l))
        report("PASS", "one-answer-marker", "one **Response:** line per question, one spelling"
               + (f". {inside} answer(s) are written inside the bold marks (**Response: words**): this check reads them, "
                  "and a search for '**Response:**' does not" if inside else ""))
    # The owner may answer in the file as plain text: a question in a table has no place for an answer.
    if in_table:
        report("FAIL", "questions-not-in-tables", f"{len(in_table)} question(s) or concern(s) sit in a table row: "
               + ", ".join(in_table[:8]) + ". Give each its own section and its own **Response:** line")
    else:
        report("PASS", "questions-not-in-tables", "no question or concern is asked in a table")
    if unmarked:
        report("NOTE", "open-is-marked-open",
               f"{len(unmarked)} unanswered question(s) have a bare marker, not '_(open)_': " + ", ".join(unmarked[:8]))
    # How many are open, and how far back they go. Never a failure: whether an old question is
    # obsolete takes a read of it with the owner, and how long is too long is the project's call.
    if open_now:
        rounds_back = sorted({r for _, r in open_now if r is not None})
        span = f"; they go back to Round {rounds_back[0]}" if rounds_back else ""
        unknown = sum(1 for _, r in open_now if r is None)
        if unknown and rounds_back:
            span += f", and {unknown} are under a heading with no round number (round not known)"
        # Oldest first, with the round each was asked: what waits on the owner as a list. No limit is set here.
        oldest = sorted((x for x in open_now if x[1] is not None), key=lambda x: x[1])[:8]
        listed = ". Oldest: " + ", ".join(f"{i} (Round {r})" for i, r in oldest) if oldest else ""
        report("NOTE", "open-questions", f"{len(open_now)} of {total} questions are open{span}{listed}. "
               "Read them through with the owner when that's too many for this project")
    else:
        report("NOTE", "open-questions", f"none of {total} questions is open")


# ---------------------------------------------------------------- ledger
ROW_ID = re.compile(r"^[A-Z]?[EU]-?\d+$")  # E12, U3; a project's own letter may come first (FE12)


def check_ledger(root, ledger, questions):
    if not ledger:
        return
    rows, problems = 0, []
    for header, cells in table_rows(read(ledger)):
        if not cells or not ROW_ID.match(cells[0]):
            continue
        rows += 1
        get = lambda *n: (cells[col(header, *n)] if col(header, *n) is not None and col(header, *n) < len(cells) else "")
        est, actual, shipped, product = get("Estimate"), get("Actual"), get("Round shipped", "shipped"), get("Product")
        if re.search(r"\d\s*(h|hr|hrs|hours?|days?|d|weeks?)\b", est, re.I):
            problems.append(f"{cells[0]}: the estimate '{est}' is in time, not points")
        if shipped and not actual:
            problems.append(f"{cells[0]}: shipped in Round {shipped} with no actual")
        if is_placeholder(product):
            problems.append(f"{cells[0]}: no product")
    if rows == 0:
        rounds = max((len(parse_questions(q)[1]) for q in questions), default=0)
        # No count of rounds fails this: a project may ask for several rounds before anything is built.
        report("NOTE", "ledger-kept", f"the ledger has no rows yet, after {rounds} round(s) of questions: estimate before the first build or draft")
        return
    if problems:
        report("FAIL", "ledger-kept", "; ".join(problems[:12]))
    else:
        report("PASS", "ledger-kept", f"{rows} rows: every one has a product, points, and an actual where it shipped")


# ---------------------------------------------------------------- knowledge base
TICKED = re.compile(r"`([^`]+)`")
ID_LIKE = re.compile(r"^[A-Z][A-Z0-9]*(\.[A-Z0-9<>\[\]n]+)*$")


def looks_like_path(tok):
    if ID_LIKE.match(tok) or "://" in tok or tok.startswith(("python", "bash", "git ")):
        return False
    return "/" in tok or "." in tok or " " in tok


def as_pattern(tok):
    """A map's path with its placeholders turned into wildcards: <name>, [name], YYYY-MM-DD."""
    return re.sub(r"<[^>]+>|\[[^\]]+\]|YYYY(?:-MM(?:-DD)?)?", "*", tok)


def resolves(root, base, tok):
    """True when the path is on disk; None when it is a pattern that matches nothing yet; False when it is gone."""
    pat = as_pattern(tok)
    is_pattern = any(c in pat for c in "*?")
    for start in ([os.path.expanduser(pat)] if pat.startswith(("~", "/")) else
                  [os.path.join(root, base, pat), os.path.join(root, pat)]):
        if glob.glob(start) if is_pattern else os.path.exists(start):
            return True
    return None if is_pattern else False


def check_kb(root, kb, questions, focus=None, lessons=None):
    if not kb or not os.path.isdir(kb):
        return
    maps = sorted(glob.glob(os.path.join(kb, "maps", "*.md")))
    gone, unmapped, unmatched, rows = [], [], [], 0
    for mp in maps:
        text = read(mp)
        rel = os.path.relpath(mp, root)
        m = re.search(r"under\s+`([^`]+/)`", text)
        base = m.group(1) if m else ""
        for header, cells in table_rows(text):
            pc = col(header, "Path", "Where")
            if pc is None or pc >= len(cells) or is_placeholder(cells[0]):
                continue
            rows += 1
            for tok in TICKED.findall(cells[pc]):
                if not looks_like_path(tok):
                    continue
                found = resolves(root, base, tok)
                if found is None:
                    unmatched.append(f"{rel}: {tok}")
                elif not found:
                    gone.append(f"{rel}: {tok}")
        if base and os.path.isdir(os.path.join(root, base)):
            named = TICKED.findall(text)
            tops = {t.split("/")[0] for t in named}
            pats = [as_pattern(t) for t in named]
            for entry in sorted(os.listdir(os.path.join(root, base))):
                if entry.startswith(".") and entry not in tops:
                    continue
                if entry in tops or any(fnmatch.fnmatch(entry, p) for p in pats):
                    continue
                if os.path.join(root, base, entry) == os.path.abspath(kb):
                    continue
                unmapped.append(os.path.join(base, entry))
    if not maps:
        report("NOTE", "kb-paths-exist", "no maps in kb/maps yet: add one when things can't be found in a folder")
    else:
        if gone:
            report("FAIL", "kb-paths-exist", "GONE: " + "; ".join(gone[:15]))
        else:
            report("PASS", "kb-paths-exist", f"{len(maps)} map(s), {rows} rows: every path named is on disk")
        if unmatched:
            # A path written as a pattern (a wildcard, a placeholder, a date) says where things will be. Nothing there yet is no fault.
            report("NOTE", "kb-path-patterns", f"{len(unmatched)} path(s) written as a pattern match nothing on disk yet: "
                   + "; ".join(unmatched[:8]))
        if unmapped:
            report("FAIL", "kb-nothing-unmapped", "UNMAPPED: " + "; ".join(unmapped[:15]))
        else:
            report("PASS", "kb-nothing-unmapped", "every top-level file and folder of a mapped folder has a row")
    focus = focus or first_existing(kb, ["FOCUS.md", "focus.md"])
    if focus and questions:
        newest_q = max(questions, key=os.path.getmtime)
        stale = os.path.getmtime(newest_q) - os.path.getmtime(focus) > SETTINGS["stale_hours"] * 3600
        newest_round = newest_round_asks(newest_q)[0]
        # A focus page that names the newest round was written for it. What is newer in the questions
        # file is then what a person answered since: the normal state at the start of the next round.
        if stale and newest_round is not None and re.search(rf"\bRound\s+{newest_round}\b", read(focus)):
            report("NOTE", "focus-is-current", f"{os.path.relpath(newest_q, root)} has changed since the focus page was written "
                   f"for Round {newest_round}: answers, most likely. Read them, then rewrite the focus page this round")
        elif stale:
            report("FAIL", "focus-is-current",
                   f"STALE: {os.path.relpath(focus, root)} is older than {os.path.relpath(newest_q, root)}")
        else:
            report("PASS", "focus-is-current", "the focus page is as new as the newest questions file")
    lessons = lessons or first_existing(kb, ["LESSONS.md", "lessons.md"]) or first_existing(root, ["LESSONS.md"])
    if lessons:
        text = re.sub(r"<!--.*?-->", "", read(lessons), flags=re.S)
        blocks = re.split(r"^(?:###\s+|\*\*)[A-Z]?L-?\d+", text, flags=re.M)[1:]  # L-3, or FL-3 with a project's letter
        bad = sum(1 for b in blocks[:SETTINGS["lessons_checked"]] if not re.search(r"how it was found|found by|what happened", b, re.I)
                  or not re.search(r"from now on|rule|what we do", b, re.I))
        if not blocks and long_enough(text):
            report("FAIL", "lessons-shaped", f"could not read any lesson in {os.path.relpath(lessons, root)}: "
                   'it looks for headings like "### L-3" or "**L-3. "')
        elif not blocks:
            report("NOTE", "lessons-shaped", "no lessons yet")
        elif bad:
            report("FAIL", "lessons-shaped", f"{bad} of the newest {min(10, len(blocks))} lessons lack how it was found, or the rule from now on")
        else:
            report("PASS", "lessons-shaped", f"{len(blocks)} lessons; the newest say how each was found and what changed")
    wow = first_existing(kb, ["WAYS_OF_WORKING.md"])
    if wow:
        owners = {}
        for header, cells in table_rows(read(wow)):
            oc = col(header, "Owns")
            if oc is None or oc >= len(cells) or is_placeholder(cells[0]):
                continue
            for tok in TICKED.findall(cells[oc]):
                if tok.endswith("/"):
                    owners.setdefault(tok, []).append(cells[0])
        twice = [f"{f} ({', '.join(t)})" for f, t in owners.items() if len(set(t)) > 1]
        if twice:
            report("FAIL", "one-owner-per-folder", "; ".join(twice))
        elif owners:
            report("PASS", "one-owner-per-folder", f"{len(owners)} folders, each with one owning team")


# ---------------------------------------------------------------- notes between teams
NOTE_HEAD = re.compile(r"^###\s+([A-Z]{0,3}N-?\d+)\b")
NOTE_STATUS = re.compile(r"^\*\*Status:\*\*\s*\[?\s*(open|in progress|done|won't do|wont do)", re.I)
NOTE_KIND = re.compile(r"^\*\*Kind:\*\*\s*(.*)$", re.I)


def read_notes(path):
    """Notes under the Active heading: (id, status or None, asks something)."""
    text = re.sub(r"<!--.*?-->", "", read(path), flags=re.S)
    active = re.split(r"^##\s+Archived\b", text, flags=re.M | re.I)[0]
    notes, cur = [], None
    for line in active.splitlines():
        h = NOTE_HEAD.match(line)
        if h:
            cur = {"id": h.group(1), "status": None, "asks": True}
            notes.append(cur)
        elif cur is not None:
            s, k = NOTE_STATUS.match(line), NOTE_KIND.match(line)
            if s and cur["status"] is None:
                cur["status"] = s.group(1).lower()
            if k and "nothing asked" in k.group(1).lower():
                cur["asks"] = False
    return notes


def check_notes(root, notes_files):
    """A note, never a failure: which notes that ask for something are still open, by file."""
    if not notes_files:
        return
    parts, without = [], []
    for path in notes_files:
        rel = os.path.relpath(path, root)
        asking = [n for n in read_notes(path) if n["asks"]]
        still = [n["id"] for n in asking if n["status"] in ("open", "in progress")]
        without += [f"{rel} {n['id']}" for n in asking if n["status"] is None]
        if still:
            parts.append(f"{rel}: {', '.join(still)}")
    detail = ("open or in progress: " + "; ".join(parts)) if parts else "no note that asks for something is open"
    if without:
        detail += f". {len(without)} note(s) that ask for something have no **Status:** line: " + ", ".join(without[:8])
    report("NOTE", "notes-open", detail)


# ---------------------------------------------------------------- rules and what checks them
RULE_HEAD = re.compile(r"^#{1,4}\s+(R-[A-Z][A-Z_]*-\d+)\b")
GUARD_LINE = re.compile(r"^\*\*(?:Guarded by|Checked by)[.:]?\*\*[.:]?\s*(.*)$", re.I)
NO_GUARD = re.compile(r"^(none|nothing|not yet|no check|n/a|tbd)\b", re.I)


def read_rules(kb):
    """Every rule under kb/rules: its id, and what its 'Guarded by' line names ('' when it names nothing)."""
    rules = []
    for path in sorted(glob.glob(os.path.join(kb, "rules", "**", "*.md"), recursive=True)):
        current = None
        for line in re.sub(r"<!--.*?-->", "", read(path), flags=re.S).splitlines():
            h = RULE_HEAD.match(line)
            if h:
                current = {"id": h.group(1), "guard": ""}
                rules.append(current)
                continue
            g = GUARD_LINE.match(line.strip())
            if g and current is not None:
                named = g.group(1).strip().strip("*").strip()
                current["guard"] = "" if (is_placeholder(named) or NO_GUARD.match(named)) else named
    return rules


def check_rules(kb):
    """A requirement becomes an eval: each rule names what checks it besides the builder's word. A note, never
    a failure: 'the owner's review' is an honest answer, and so is 'none yet' while it is said."""
    if not kb:
        return
    rules = read_rules(kb)
    if not rules:
        return
    bare = [r["id"] for r in rules if not r["guard"]]
    if bare:
        report("NOTE", "rules-checked", f"{len(bare)} of {len(rules)} rule(s) name nothing that checks them: "
               + ", ".join(bare[:12]) + ("..." if len(bare) > 12 else "")
               + ". Each needs a test, an eval case, a reader who didn't build it, or the owner's review, named in its 'Guarded by' line")
    else:
        report("PASS", "rules-checked", f"all {len(rules)} rule(s) name what checks them")


# ---------------------------------------------------------------- what a change touches
def touching(root, agents, kb, words):
    """List the lines of the decisions, the rules, the product page and the agent's instructions that
    name any of the words. With no words, the files changed since the last commit are used."""
    if not words:
        changed = (git(root, "diff", "--name-only", "HEAD") or "").split()
        words = sorted(set(changed) | {os.path.basename(c) for c in changed})
        if not words:
            print("touching: no words given, and no file has changed since the last commit.")
            return
    places = [agents, first_existing(root, ["docs/PRODUCT.md", "PRODUCT.md"])]
    if kb:
        places += [first_existing(kb, ["DECISIONS.md", "decisions.md"]), first_existing(kb, ["ASSUMPTIONS.md", "assumptions.md"])]
        places += sorted(glob.glob(os.path.join(kb, "rules", "*.md")))
    places = [p for p in places if p]
    found = 0
    for path in places:
        for n, line in enumerate(read(path).splitlines(), 1):
            hit = [w for w in words if w.lower() in line.lower()]
            if hit and line.strip() and not set(line.strip()) <= set("|-: "):
                found += 1
                print(f"{os.path.relpath(path, root)}:{n}  [{', '.join(hit[:3])}]  {line.strip()[:200]}")
    read_in = ", ".join(os.path.relpath(p, root) for p in places) or "no file"
    print(f"\ntouching: {found} line(s) name {', '.join(words[:6])}{'...' if len(words) > 6 else ''}. Read in: {read_in}. "
          "It finds words, not meanings: none found is not the same as nothing decided.")


# ---------------------------------------------------------------- work on one machine only
def git(root, *args):
    try:
        r = subprocess.run(["git", "-C", root, *args], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return r.stdout if r.returncode == 0 else None


def check_visible_work(root):
    """List what no remote has. A note, never a failure: some work waits on purpose, and the owner knows which.
    It reads; it fetches nothing; it never prints a remote's address, which can hold a credential."""
    top = git(root, "rev-parse", "--show-toplevel")
    if top is None:
        return
    top = top.strip()
    found = []
    remotes = [r for r in (git(top, "remote") or "").split() if r]
    if not remotes:
        n = len((git(top, "rev-list", "--all") or "").split())
        found.append(f"no remote: all {n} commit(s) are on this machine only")
    else:
        for line in (git(top, "for-each-ref", "--format=%(refname:short)", "refs/heads") or "").splitlines():
            ahead = len((git(top, "rev-list", line, "--not", "--remotes") or "").split())
            if ahead:
                found.append(f"branch {line}: {ahead} commit(s) no remote has")
    trees = [l[9:] for l in (git(top, "worktree", "list", "--porcelain") or "").splitlines() if l.startswith("worktree ")]
    for tree in trees or [top]:
        changed = [l for l in (git(tree, "status", "--porcelain") or "").splitlines() if l.strip()]
        if changed:
            where = "this folder" if os.path.realpath(tree) == os.path.realpath(top) else "worktree " + os.path.basename(tree)
            found.append(f"{where}: {len(changed)} file(s) changed or new, not committed")
    stashes = len((git(top, "stash", "list") or "").splitlines())
    if stashes:
        found.append(f"{stashes} stash(es)")
    if found:
        report("NOTE", "work-on-one-machine", "; ".join(found) + ". As of the last fetch. If any of it should be seen by others, commit and push it")
    else:
        report("PASS", "work-on-one-machine", "nothing here that a remote doesn't have, as of the last fetch")


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project", nargs="?", default=".")
    ap.add_argument("--agents")
    ap.add_argument("--questions", action="append")
    ap.add_argument("--ledger")
    ap.add_argument("--kb")
    ap.add_argument("--focus")
    ap.add_argument("--index")
    ap.add_argument("--hub")
    ap.add_argument("--decisions", help="this project's decisions page, when it isn't kb/DECISIONS.md")
    ap.add_argument("--lessons", help="this project's lessons page, when it isn't kb/LESSONS.md")
    ap.add_argument("--assumptions", help="this project's assumptions page, when it isn't kb/ASSUMPTIONS.md")
    ap.add_argument("--question-prefix", default="Q", help='what question ids start with; several as "FQ,Q". Concerns are C, and FC for FQ')
    ap.add_argument("--since-round", type=int)
    ap.add_argument("--empty-start-lines", type=int, default=SETTINGS["empty_start_lines"],
                    help="a file with more lines than this that yields nothing readable is a fault, not an empty start (default 20)")
    ap.add_argument("--stale-hours", type=float, default=SETTINGS["stale_hours"],
                    help="the focus page fails when it is this many hours older than the newest questions file (default 6)")
    ap.add_argument("--lessons-checked", type=int, default=SETTINGS["lessons_checked"],
                    help="how many of the newest lessons are checked for their shape (default 10)")
    ap.add_argument("--notes", action="append", help="a notes file between teams (repeatable); by default docs/notes/*.md and kb/notes/*.md")
    ap.add_argument("--touching", nargs="*", metavar="WORD", help="list the decisions, rules and ground rules that name these words or paths, "
                    "then stop. With no words: the files changed since the last commit")
    a = ap.parse_args()
    SETTINGS.update(empty_start_lines=a.empty_start_lines, stale_hours=a.stale_hours, lessons_checked=a.lessons_checked)
    global PREFIX
    PREFIX = a.question_prefix
    root = os.path.abspath(a.project)
    if not os.path.isdir(root):
        sys.exit(f"Not a folder: {root}")
    def full(p):
        """A path given on the command line: absolute, or relative to the project, or to where you ran it."""
        if os.path.isabs(p):
            return p
        in_project = os.path.join(root, p)
        if os.path.exists(in_project) or not os.path.exists(p):
            return in_project
        return os.path.abspath(p)
    agents = full(a.agents) if a.agents else first_existing(root, ["AGENTS.md"])
    kb = full(a.kb) if a.kb else first_existing(root, ["kb"])
    ledger = full(a.ledger) if a.ledger else first_existing(root, LEDGER_PLACES)
    focus = full(a.focus) if a.focus else None
    index = full(a.index) if a.index else None
    hub = full(a.hub) if a.hub else None
    own = {name: full(given) for name, given in (("DECISIONS.md", a.decisions), ("LESSONS.md", a.lessons),
                                                   ("ASSUMPTIONS.md", a.assumptions)) if given}
    if a.questions:
        questions = [full(q) for q in a.questions]
    else:
        one = first_existing(root, ["docs/QUESTIONS.md", "QUESTIONS.md"])
        questions = [one] if one else sorted(
            p for p in glob.glob(os.path.join(root, "*QUESTIONS*.md")) + glob.glob(os.path.join(root, "docs", "*QUESTIONS*.md")))
    for named in [q for q in questions if not os.path.exists(q)] + [x for x in (agents, ledger, kb, focus, index, hub, *own.values()) if x and not os.path.exists(x)]:
        sys.exit(f"Not found: {named}")

    if a.touching is not None:
        touching(root, agents, kb, a.touching)
        return
    notes_files = [full(n) for n in a.notes] if a.notes else sorted(
        glob.glob(os.path.join(root, "docs", "notes", "*.md")) + (glob.glob(os.path.join(kb, "notes", "*.md")) if kb else []))
    for named in [n for n in notes_files if not os.path.exists(n)]:
        sys.exit(f"Not found: {named}")

    check_start_files(root, agents, questions, ledger, kb, hub, focus, index, own)
    check_readme(root, kb, index)
    check_agent_file(agents)
    check_questions(root, questions, a.since_round)
    # A spoke's rows may be kept in the hub's ledger: read that one when this repository has none.
    check_ledger(root, ledger or (hub and first_existing(hub, LEDGER_PLACES)), questions)
    check_kb(root, kb, questions, focus, own.get("LESSONS.md"))
    check_rules(kb)
    check_notes(root, notes_files)
    check_visible_work(root)

    width = max(len(n) for _, n, _ in RESULTS)
    for level, name, detail in RESULTS:
        print(f"{level:4}  {name:{width}}  {detail}")
    fails = sum(1 for l, _, _ in RESULTS if l == "FAIL")
    notes = sum(1 for l, _, _ in RESULTS if l == "NOTE")
    print(f"\ncheck_project: {len(RESULTS) - fails - notes} passed, {fails} failed, {notes} to read.")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()

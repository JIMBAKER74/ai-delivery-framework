# Checks

## Purpose

Find out whether the project's files are being kept, without reading every one. A script reads them, in seconds.

A file check tells you a habit has slipped. It can't tell you whether the agent does the right thing when a situation is put to it: that's an eval ([9-evals](../9-evals/README.md)). Neither tells you the product is right: that takes someone using it.

## The file checks

```bash
python3 ../ai-delivery-framework/8-checks/check_project.py .
```

From the project's folder. It changes nothing. Each line is `PASS`, `FAIL` or `NOTE` with the check's name; the exit code is 1 if anything failed. If your files aren't in the usual places, name them: `--agents`, `--questions` (repeatable), `--ledger`, `--kb`, `--focus`, `--index`, `--notes` (repeatable).

- **A project that took up the framework part-way:** `--since-round N` checks only questions from Round N on, and `--question-prefix W` reads a number series that starts with other letters. A series written with a hyphen is named with it: `--question-prefix PQ-` reads `### PQ-12 — the title`, and its concerns as `PC-12`. A project that split from another names both series, `--question-prefix FQ,Q`: concerns are then read as `C` and `FC`, and a ledger row or a lesson may carry the project's letter (`FE12`, `FL-3`).
- **How it reads a round:** from a heading of the first three levels with "Round N" anywhere in it: `## Round 12` and `## New questions (Round 12)` both name one. The round lasts until the next heading at that level or above. If that heading has no round number, the questions under it are counted as "round not known", not as the round above. The layouts it was tried on are in [`tests/`](tests/test_rounds.py): `python3 8-checks/tests/test_rounds.py`. The same run fails if the table below names a check the script doesn't report, or leaves one out.
- **One repository of several:** `--hub PATH` counts a starting file kept at the hub as found, and says which. The product page and the ledger are the hub's to keep; for any other it also prints a note, because a repository opened alone needs its own. If the repository keeps its decisions, lessons or assumptions under other names, say where: `--decisions`, `--lessons`, `--assumptions`.
- **Three figures the script needs, which are yours to set:** `--stale-hours` (the focus page fails when it is this much older than the newest questions file; 6 unless you say), `--empty-start-lines` (a file longer than this that yields nothing readable is a fault and not an empty start; 20), and `--lessons-checked` (how many of the newest lessons are checked for their shape; 10). The defaults are this framework's, not a rule.
- **Before removing, switching off or leaving out something:** `--touching WORD…` lists every line of the decisions, the rules, the product page, the assumption log and the agent's instructions that names one of the words or paths, and stops there. With no words it uses the files changed since the last commit. It finds words, not meanings: when it finds nothing, that isn't the same as nothing having been decided ([5-decisions](../5-decisions/README.md)).
- **A check that finds nothing to read in a file that isn't empty fails.** It never reports a kept file as "none yet".

| Check | Passes when | Page |
|---|---|---|
| `start-files` | The nine starting files exist | [0-start](../0-start/README.md) |
| `start-files-at-hub` | *(a note)* With `--hub`: which files were counted at the hub that a repository opened alone needs for itself | [adapt: a hub and several repositories](../adapt/one-team-to-many.md#3-a-hub-and-several-repositories) |
| `readme-points-to-kb` | The project's README names the knowledge base, so whoever opens the folder is sent there | [0-start](../0-start/README.md) |
| `agent-file-is-a-map` | The agent's instructions name the framework version and the owner has written the Always list. It also prints the file's length, as a note: a map that has grown into a manual stops being read, and how long is too long is yours to judge | [0-start](../0-start/README.md) |
| `questions-shaped` | Every open question has a `Question:` line and a default | [5-decisions](../5-decisions/README.md) |
| `one-answer-marker` | Every question has exactly one `**Response:**` line, and no other spelling is used. An answer typed inside the label's bold marks (`**Response: words**`) is read, and the line says how many there are, because a plain search for the label misses them | [5-decisions](../5-decisions/README.md) |
| `questions-not-in-tables` | No question or concern is asked in a table row: the owner may answer in the file as plain text, and each needs its own place for the answer | [5-decisions](../5-decisions/README.md) |
| `open-is-marked-open` | *(a note)* Unanswered questions read `_(open)_`, not a bare marker | [5-decisions](../5-decisions/README.md) |
| `questions-before-adoption` | *(a note, with `--since-round`)* How many questions were asked before the project took up the framework, or sit under a heading with no round number. They are counted and not checked | [0-start](../0-start/README.md) |
| `open-questions` | *(a note)* How many questions are open, how far back they go, and the oldest of them with the round each was asked. It never fails: whether an old question is obsolete takes a read of it, and how many is too many is the project's call | [5-decisions](../5-decisions/README.md) |
| `owner-reading` | *(a note)* About how many words the newest round puts in front of the owner in the questions file. It doesn't count older rounds that are still open, or anything outside the questions file. It never fails and no number is too many by rule: the owner sees it and says when it is | [5-decisions](../5-decisions/README.md) |
| `rules-checked` | Every rule in `kb/rules/` names, in its "Guarded by" line, what checks it besides the builder's word: a test, an eval case, a reader who didn't build it, or the owner's review. Rules that name nothing are listed, as a note | [9-evals](../9-evals/README.md) |
| `ledger-kept` | Each row has a product and points, never hours or days; every shipped piece has an actual. An empty ledger is a note, with the number of rounds so far, and never a failure | [6-effort](../6-effort/README.md) |
| `kb-paths-exist` | Every path a map names is on disk. A path written as a pattern (`logs/*/run.json`, `<name>`, `YYYY-MM-DD`) passes when something matches it | [4-knowledge-base](../4-knowledge-base/README.md) |
| `kb-path-patterns` | *(a note)* Paths written as a pattern that match nothing on disk yet. No fault: a pattern says where things will be | [4-knowledge-base](../4-knowledge-base/README.md) |
| `kb-nothing-unmapped` | Every file and folder at the top of a mapped folder has a row, or is named under "Not mapped" | [4-knowledge-base](../4-knowledge-base/README.md) |
| `newest-round-asks` | *(a note)* The newest round of the questions file asks no question and raises no concern. On unfinished work that is a sign the agent has stopped comparing what it does with the rules | [2-ways-of-working](../2-ways-of-working/README.md) |
| `focus-is-current` | The focus page is as new as the newest questions file. When the focus page names the newest round and the questions file is newer, it is a note and not a failure: a person has answered since, which is the normal state at the start of the next round | [4-knowledge-base](../4-knowledge-base/README.md) |
| `lessons-shaped` | The newest lessons say how each was found and what changed | [5-decisions](../5-decisions/README.md) |
| `framework-checked` | *(a note)* When the project was last read against the framework, from the `Framework:` line of the agent's instructions (the line may be wrapped), or that it hasn't been yet | [8-checks](#checking-the-project-against-the-framework) |
| `one-owner-per-folder` | No folder is owned by two teams | [3-teams](../3-teams/README.md) |
| `notes-open` | *(a note)* In each notes file between teams: the notes that ask for something and are still open or in progress, and any that ask for something and have no status | [3-teams](../3-teams/README.md) |
| `work-on-one-machine` | *(a note)* In a git repository: commits no remote has, files changed and not committed in this folder or any worktree, and stashes. It fetches nothing, so it is as of the last fetch, and it never prints a remote's address | [2-ways-of-working](../2-ways-of-working/README.md) |

**What the script can't see:** whether the Always list was written by the owner or typed by an agent; whether a rule is filled in beyond the line that names its check; whether a path named outside the maps is on disk; whether an answer given in conversation reached the file; whether a rule quotes the owner exactly; whether a ticked box was really seen; whether the report said what it depended on. Those are read by a person, or tested with an eval.

**Running it on the past.** Check out an earlier state of the project from git and run the same script. It shows when a habit arrived and when it slipped.

## Checking the project against the framework

The framework isn't read once. A project takes up a few parts on day one and more as it grows, and what it took up drifts: a rule stops being cited, a page stops being kept, a piece the project now needs was never added. The file check catches some of that. The rest takes a read of the project against the framework.

**When.**

- At each gate.
- When the project grows: a team, a repository, a product, or a person who answers is added.
- When the framework's version changes ([UPGRADING.md](../UPGRADING.md)).
- When the work has got less focused after a long stretch of change.
- On whatever cadence the owner sets. No number of rounds is given here.

**How.** Best done by a session that didn't do the recent work.

1. Run the file check.
2. Go down [what a project has, and when](../kb/maps/WHAT_A_PROJECT_HAS.md), line by line. For each, write one of four: in use and kept, with where it was seen; in use and drifted; not in use and not needed yet, with why; not in use and needed now, with what happened that calls for it.
3. For each part in use, read that part's "Check it" list. It says what a script can't see.
4. Use [the framework's kb](../kb/KB_INDEX.md) to find the page for anything that looks wrong. Don't re-read every page.

**What comes of it.** A short section in the round's report: what drifted and what is needed now, each as a fix made, a question, or a row under "Put off" on the focus page. The date goes on the `Framework:` line of `AGENTS.md`, and the file check prints it (`framework-checked`).

**What it is not.** It is not a reason to set up everything that has a page. A simple project stays simple, and "not needed yet" is a complete answer.

The prompt for it is on [the prompts page](../2-ways-of-working/templates/PROMPTS.md).

## Publishing safely

For anything that will be public, run [`tools/check_public.sh`](../tools/check_public.sh) before every commit and push. It stops on addresses, keys, prices, machine paths and every string in a private patterns file that you keep outside the public folder. It searches the commits too, since a push publishes them: each message, and the address each commit is by. Put a work address or a company's domain in the private patterns file, and a commit made under it is stopped before it leaves. And check before the push, not after: amending or deleting takes a commit off a branch, and the code host can still serve it to anyone who has its number. It finds strings; it can't find a sentence that says too much. Read every file before it's committed.

## Set it up

Nothing to install: the script needs only Python 3. Add the command to the last section of your `AGENTS.md` (the template has it) so it runs before every report.

## Keep it

- **The agent:** runs the file checks before every report and fixes or reports each failure.
- **When a check fails for a good reason,** change the project's files or say why in `kb/DECISIONS.md`. Don't quietly stop running it.

## Check it

The newest report says the checks were run and what they found.

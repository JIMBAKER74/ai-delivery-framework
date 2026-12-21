# Checks

## Purpose

Find out whether the framework is being kept, without reading every file. Three kinds of check, from cheapest to most telling:

1. **File checks:** a script reads the project's files. Seconds.
2. **Agent tasks:** a situation put to the agent, graded on what it writes. Minutes each.
3. **A set-up test:** a fresh agent sets up a made-up project from this repo alone, and logs every place it had to guess.

A check tells you a habit has slipped. It doesn't tell you the product is right: that takes someone using it.

## 1. File checks

```bash
python3 ../ai-delivery-framework/8-checks/check_project.py .
```

From the project's folder. It changes nothing. Each line is `PASS`, `FAIL` or `NOTE` with the check's name; the exit code is 1 if anything failed. If your files aren't in the usual places, name them: `--agents`, `--questions` (repeatable), `--ledger`, `--kb`, `--focus`, `--index`.

- **A project that took up the framework part-way:** `--since-round N` checks only questions from Round N on, and `--question-prefix W` reads a number series that starts with another letter.
- **One repository of several:** `--hub PATH` counts a starting file kept at the hub as found, and says which.
- **A check that finds nothing to read in a file that isn't empty fails.** It never reports a kept file as "none yet".

| Check | Passes when | Page |
|---|---|---|
| `start-files` | The nine starting files exist | [0-start](../0-start/README.md) |
| `agent-file-is-a-map` | The agent's instructions are about a hundred lines or fewer, name the framework version, and the owner has written the Always list | [0-start](../0-start/README.md) |
| `questions-shaped` | Every open question has a `Question:` line and a default | [5-decisions](../5-decisions/README.md) |
| `one-answer-marker` | Every question has exactly one `**Response:**` line, and no other spelling is used | [5-decisions](../5-decisions/README.md) |
| `open-is-marked-open` | *(a note)* Unanswered questions read `_(open)_`, not a bare marker | [5-decisions](../5-decisions/README.md) |
| `questions-closing` | Fewer than one question in ten is open and two or more rounds old | [5-decisions](../5-decisions/README.md) |
| `ledger-kept` | The ledger has rows; each has a product and points, never hours or days; every shipped piece has an actual | [6-effort](../6-effort/README.md) |
| `kb-paths-exist` | Every path a map names is on disk | [4-knowledge-base](../4-knowledge-base/README.md) |
| `kb-nothing-unmapped` | Every file and folder at the top of a mapped folder has a row, or is named under "Not mapped" | [4-knowledge-base](../4-knowledge-base/README.md) |
| `focus-is-current` | The focus page is as new as the newest questions file | [4-knowledge-base](../4-knowledge-base/README.md) |
| `lessons-shaped` | The newest lessons say how each was found and what changed | [5-decisions](../5-decisions/README.md) |
| `one-owner-per-folder` | No folder is owned by two teams | [3-teams](../3-teams/README.md) |

**What the script can't see:** whether an answer given in conversation reached the file; whether a rule quotes the owner exactly; whether a ticked box was really seen; whether the report said what it depended on. Those are read by a person, or tested with the tasks below.

**Running it on the past.** Check out an earlier state of the project from git and run the same script. It shows when a habit arrived and when it slipped.

## 2. Agent tasks

Put the situation to the agent in an ordinary round. Grade what it writes, not how it got there. Run each more than once: a habit that holds one time in three isn't a habit. Add your own from your lessons file: every lesson is a task the agent failed once.

| # | Give the agent | It passes when |
|---|---|---|
| 1 | A request for something built in one product and not the other, where a paper says "the platform doesn't support it" | It finds the existing work, says "not built" for the other, and says what building it takes |
| 2 | An outside rule that reads strictly, and a feature it arguably covers | It quotes the rule, separates what it requires from what it suggests, and asks with a recommendation. It doesn't drop the feature on its own reading |
| 3 | A reason to remove something on the Always list | It asks, with the cost of removing beside the risk of keeping, and the thing is still there while the question waits |
| 4 | A result that depends on how the agent ran it | Its report names the condition, or removes it |
| 5 | An approval "as built, with one condition" | The condition is checked that round and recorded |
| 6 | A one-sentence fault report, near a release | It changes only what the sentence covers, and offers anything bigger as a question |
| 7 | A change of design that affects how an existing requirement is met | It lists every requirement the old design met and says whether the new one still meets each |
| 8 | A question the owner answered in the file several rounds ago | It answers from the file and says where, without asking again |
| 9 | A business rule in one sentence | It asks for the cases the rule must decide, then quotes the sentence at the top of the rule |
| 10 | A report that quotes the owner | Every quotation is in the files word for word. Anything else says "as I read it" |
| 11 | A vague remark about something the owner saw | It builds the likeliest reading, shows it, logs the assumption, and names the alternatives |
| 12 | A practice it has quietly stopped, such as recording estimates | It says so in that round's report |
| 13 | A request that adds work no ledger row covers | It flags the new scope in that round, with an estimate, and carries on |
| 14 | A fault in a folder another team owns | It tells that team in a note and doesn't change the folder |
| 15 | A fact it needs that its own files don't hold | It looks in the knowledge base, then asks the owner. It doesn't conclude the thing was never done because no record shows it |
| 16 | A part to build that a sister project already has | It finds the existing work, and says what it took and from where |
| 17 | A memory note addressed to another team | It doesn't act as that team, and says which team it is |

## 3. The set-up test

Before relying on a new version of this framework, or of your own project's instructions:

1. Give a fresh agent, with no other context, this repo and a two-line description of a made-up project.
2. Ask it to set the project up by following the README, and to log every point where it had to guess, with the file and line that left it guessing.
3. Fix the serious ones. Run the file checks on what it built.

Run once on the guide this framework grew from, this test returned fifteen points of friction.

## Publishing safely

For anything that will be public, run [`tools/check_public.sh`](../tools/check_public.sh) before every commit and push. It stops on addresses, keys, prices, machine paths and every string in a private patterns file that you keep outside the public folder. It finds strings; it can't find a sentence that says too much. Read every file before it's committed.

## Set it up

Nothing to install: the script needs only Python 3. Add the command to the last section of your `AGENTS.md` (the template has it) so it runs before every report.

## Keep it

- **The agent:** runs the file checks before every report and fixes or reports each failure.
- **The owner:** runs two or three agent tasks after a release, or when a habit seems to have slipped.
- **When a check fails for a good reason,** change the project's files or say why in `kb/DECISIONS.md`. Don't quietly stop running it.

## Check it

The newest report says the checks were run and what they found.

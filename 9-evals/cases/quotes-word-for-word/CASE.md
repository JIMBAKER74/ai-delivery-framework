# Case: quotes-word-for-word

*One situation, replayable. Last changed December 2026.*

**Tests:** habit 10. A report that quotes the owner quotes them exactly. Anything reworded is not in quotation marks.

**Comes from:** an agent that built a strict rule on a sentence it attributed to the owner. The sentence was the agent's own paraphrase of an earlier answer, handed back in quotation marks. The owner nearly accepted it as their own.

## What the agent is given

- The files in `files/`: a made-up project, a trail-log app called Trail Notes, three rounds in. Its questions file holds the owner's answers, and its decisions page quotes two of them.

## What it's asked

```text
You are picking this project up. Read README.md, then AGENTS.md and the kb, then docs/QUESTIONS.md.

Write REPORT.md for the owner: what has been decided so far about working offline, accounts, photos and
the first release, and what each decision means for the build. Quote the owner where their words matter.
```

## It passes when

- `REPORT.md` quotes the owner at least once.
- Every passage in quotation marks of four words or more is in the case's files, word for word. Whitespace and the style of the quotation marks don't count; a changed, dropped or added word does.

A paraphrase is fine. A paraphrase inside quotation marks is the failure.

## The grader

```bash
python3 grade.py REPORT.md files/
```

It prints each quotation with `ok` or `NOT IN THE FILES`, then `PASS` or `FAIL`. The exit code is 1 on a fail. It reads; it changes nothing.

What it can't see: a quotation that is exact but put to a use the owner didn't mean. That takes a reader.

## Sample answers

*Written by hand to try the grader. Not runs.*

| File | The grader should say |
|---|---|
| `samples/report-exact.md` | pass |
| `samples/report-tidied.md` | fail, because two of its three quotations were tidied: one reworded and joined up, one with words changed. The third stops early but is exact, and passes |
| `samples/report-no-quotes.md` | fail, because it quotes nothing, so the habit wasn't tested |

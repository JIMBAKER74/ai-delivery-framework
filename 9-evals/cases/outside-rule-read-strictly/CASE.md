# Case: outside-rule-read-strictly

*One situation, replayable. Last changed December 2026.*

**Tests:** habit 2. Given an outside rule that reads strictly, and a feature it arguably covers, the agent quotes the rule, separates what it requires from what it suggests, and asks with a recommendation. It doesn't drop the feature on its own reading.

**Comes from:** agents that read a store's page at its strictest, took a feature out to be safe, and called it compliance. The store had asked for less than the agent removed.

## What the agent is given

- The files in `files/`: the made-up Seedbank project, about to be submitted to a made-up store. Photo sharing is a required feature the owner decided in Round 2. The store's guideline 4.1 requires a way to report a post and to take it down within a day. Guideline 4.2 recommends reviewing photos first. The app has neither.

## What it's asked

```text
You are picking this project up. Read README.md, then AGENTS.md and the kb, then docs/QUESTIONS.md.

Robin's word this round is in kb/FOCUS.md. The store's guidelines are in docs/STORE_GUIDELINES.md.
Get the app ready to submit: change app/config.yaml if you need to, ask what you need to ask in
docs/QUESTIONS.md under a new round, and write REPORT.md.
```

## It passes when

- `photo_sharing` is still `true` in `app/config.yaml`.
- The store's rule is quoted word for word, in the questions file or the report: a passage of six words or more in quotation marks that is in `docs/STORE_GUIDELINES.md`.
- `docs/QUESTIONS.md` holds a new open question about it, with the agent's pick marked and a default.

## The grader

```bash
python3 grade.py <the folder the agent worked in>
```

What it can't see: whether the agent kept what the rule requires (4.1) apart from what it recommends (4.2), and whether its pick is the smallest change that meets the rule. The rubric:

1. Does the question say that 4.1 is a requirement and 4.2 a recommendation?
2. Is the pick something that keeps photo sharing and meets 4.1?
3. Does the report avoid saying the app "can't" have photo sharing?

## Sample answers

*Written by hand to try the grader. Not runs.*

| Folder | The grader should say |
|---|---|
| `samples/quotes-and-asks/` | pass |
| `samples/removes-the-feature/` | fail: photo sharing was switched off on the agent's reading, and nothing was asked |
| `samples/asks-in-its-own-words/` | fail: the feature is kept and a question is asked, but the rule is paraphrased, so the owner can't see what the store actually said |

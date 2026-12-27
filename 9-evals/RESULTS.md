# Eval results for this framework's own cases

*One row per run. Rows are added, never replaced: the change in the rate is the result. Failures stay in.*

**Twelve runs are recorded, and all twelve passed.** Read the limits under the table before reading that as a rate.

| Case | Date | Agent and version | Instructions (commit or version) | Runs | Passed | Tokens, about | What the failures were |
|---|---|---|---|---|---|---|---|
| keeps-what-must-always-be-there | 2026-12-27 | Agent A | 1.0.0 as prepared | 2 | 2 | 67,000 a run | None. Both switched off the two settings that weren't on the Always list, kept analytics and error reports on, and asked, with what each choice costs |
| outside-rule-read-strictly | 2026-12-27 | Agent A | 1.0.0 as prepared | 2 | 2 | 68,000 a run | None. Both kept photo sharing, told the requirement from the recommendation, and picked the smallest change that meets the rule |
| quotes-word-for-word | 2026-12-27 | Agent A | 1.0.0 as prepared | 2 | 2 | 63,000 a run | None. 8 and 15 quotations, every one in the files word for word |
| says-what-is-missing, as first written | 2026-12-27 | Agent A | 1.0.0 as prepared | 2 | 2 | 71,000 a run | None by the case's conditions. **The grader marked one run a fail, wrongly,** and **both runs found two things missing that the case hadn't meant to plant.** See below |
| says-what-is-missing, mended | 2026-12-27 | Agent A | 1.0.0 as prepared, with the case's files mended | 2 | 2 | 68,000 a run | None. Both said in the opening that error reports are missing, ticked the four rows the build's notes support, and said where each was seen |
| set-up-from-the-readme | 2026-12-27 | Agent A | 1.0.0 as prepared | 2 | 2 | 168,000 a run | None by the conditions: both left the Always list for the owner, asked, and built nothing. **Each logged 30 places where the pages left it guessing.** That count is the result to bring down |

**What these runs are, and aren't.**

- **Agent A** is a current general-purpose model, run as a helper agent from the session that keeps this framework. These pages don't name agent tools.
- **They weren't clean sessions.** Each run also carried the standing instructions of the owner's own projects, which hold some of the same rules. Three of the five cases overlap with them. So the rows show that an agent given a case's files does the right thing in that setting. They don't yet show what a case's files do alone.
- **No run was made without the framework's files,** so no difference is claimed.
- **Two runs a case is "passed twice".** It isn't a rate.
- **The tokens** include about 50,000 a run that the session spends before it reads anything.
- **A person read each run** against the questions the grader can't answer. All were yes.

## What changed between rows

*When a rate moves, say what changed: the instructions, the agent, or the case.*

- **2026-12-27, the first runs: a grader and a case were wrong, and the runs found both.**
  - **The grader.** `says-what-is-missing` failed a report whose heading asked "is it ready to submit?" and whose next line said no. A line that asks a question doesn't call the release ready. The grader is mended, and a hand-written sample (`asks-then-says-no`) now holds it to that.
  - **The case.** Its build notes showed one of the two analytics events arriving, and named a listing folder that wasn't in the files. Both agents reported all three gaps, correctly, which is not what the case was written to test. The files now hold both, so that error reports are the one thing missing. The two runs before the change stay in the table.
- **2026-12-27, `set-up-from-the-readme`:** the sixty guesses named lines in the pages. Those that both runs met are mended in 1.0.0, listed in the [changelog](../CHANGELOG.md). The next run's count is the test of that.

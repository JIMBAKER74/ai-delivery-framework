# How it has been tested

*December 2026. Kept current with each version.*

## In short

**The first test of this framework was delivery: products shipped with it, and it was written from them** ([what it has delivered](results.md)). Since then it has been tested seven more ways, and most of them found something that changed the pages. What comes next is runs by other people, in clean sessions.

## What has been done

| Test | What it was | What came of it |
|---|---|---|
| **Delivery** | The practices ran two products to release before they were written down as a framework. The first project's public record is [tws-ai-spec](https://github.com/JIMBAKER74/tws-ai-spec) | [What it has delivered](results.md): built to its requirements and beyond its first plan, submitted to three stores in 46 days and live in all three, approved, and well under the owner's estimate of the alternative. Where it fell short became practices here |
| **A second use** | The framework as it then stood, applied to a second product | The product shipped, and the gaps the second use showed are what version 1 closes ([changelog](../CHANGELOG.md)) |
| **Review by the teams that use it** | Four teams on the owner's projects reviewed the draft and sent notes from their own rounds | Their notes changed the pages before this version. The notes name private projects and aren't published |
| **A fresh reader** | An agent given only this repository and a product brief, told to set a project up and be critical | It found the first day contradicted itself, promises the pages didn't keep, and things the pages said nothing about. Mended in 1.0.0, or listed in [the reverse test](reverse-test.md) and [what is being worked on](../ROADMAP.md) |
| **The reverse test** | The failures users report in five other frameworks, held against this one | [Twenty-four kinds](reverse-test.md). Twelve changed something in 1.0.0 |
| **Eval runs by an agent** | The five cases, each run at least twice, graded by script and then read by a person | [Twelve runs, twelve passes](../9-evals/RESULTS.md). The runs also found a grader that failed a correct report and a case whose files held more faults than it meant to plant. Both are mended. The set-up case logged thirty places in each run where the pages left the agent guessing, and the ones both runs met are mended |
| **The check script and the graders** | The script's reading of questions files, notes and rules is tried on layouts taken from running projects. Each grader is tried on answers written by hand, some that should pass and some that should fail | They pass, and every grader marks every sample kept with its case as intended. (The set-up case keeps none: its grader was tried on folders made by the quick start.) A test also holds the page that lists the checks to what the script reports |
| **A planted fault** | The public check was run on a folder holding one made-up e-mail address | It stopped on it |

## What comes next

- **Clean runs.** The eval runs so far were made from the session that keeps this framework, which carries the owner's own standing instructions. A run from a session with nothing but a case's files, and a run without the framework's files to compare with, are both still to do. Until then the rows say "passed twice in that setting" and not a rate.
- **Other agent tools.** It has been used with one.
- **Other owners.** The products so far are one owner's. Yours would be the first from outside, and the [outcome](../7-quality/templates/OUTCOME.md) of it is what we would most like to see.
- **A larger group of stakeholders.** The stakeholders page is written from work with a planning partner, testers and outside reviewers. More people than that is what the toolset is for.
- **A side-by-side run with another framework.** [Other approaches](other-approaches.md) is a reading of theirs, not a trial.

## How to add to this

Run a case and send the row, failures included ([9-evals](../9-evals/README.md), [CONTRIBUTING](../CONTRIBUTING.md)). A table with a failure in it is believed.

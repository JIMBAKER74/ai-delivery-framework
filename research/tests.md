# What has been tested, and what hasn't

*December 2026. Kept current with each version.*

## In short

**This framework comes out of one owner's projects, and the evidence for it is those projects and that owner's judgement of them.** It has had several kinds of test. It has no recorded run of an agent against its eval cases, and no pass rate is claimed anywhere in it.

## What has been done

| Test | What it was | What came of it |
|---|---|---|
| **Use** | The practices were worked out on the owner's own products, then written down. One project's public record is [tws-ai-spec](https://github.com/JIMBAKER74/tws-ai-spec) | The pages. Every change since is in the [changelog](../CHANGELOG.md) with what prompted it |
| **Review by the teams that use it** | Four teams on the owner's projects reviewed the draft and sent notes from their own rounds | Their notes changed the pages before this version. The notes name private projects and aren't published |
| **A fresh reader** | An agent given only this repository and a product brief, told to set a project up and be critical | It found the first day contradicted itself, promises the pages didn't keep, and things the pages said nothing about. The contradictions and the promises are mended in 1.0.0. What it found missing is in [the reverse test](reverse-test.md) and [what is being worked on](../ROADMAP.md) |
| **The reverse test** | The failures users report in five other frameworks, held against this one | [Twenty-four kinds](reverse-test.md). Twelve changed something in 1.0.0 |
| **The check script** | Its reading of questions files, notes and rules is tried on layouts taken from running projects: ten cases in `8-checks/tests/` | They pass. A test also holds the page that lists the checks to what the script reports |
| **The graders** | Each of the five eval cases has answers written by hand, some that should pass and some that should fail | Every grader marks every sample as intended. That tests the graders. It isn't a run |
| **A planted fault** | The public check was run on a folder holding one made-up e-mail address | It stopped on it |

## What hasn't

- **No agent has been run against the eval cases with the results recorded.** [RESULTS.md](../9-evals/RESULTS.md) says so. Until it has rows, "the agent does the right thing" is the owner's observation and not a rate.
- **Nothing here has been compared with another framework by running both.** [Other approaches](other-approaches.md) is a reading.
- **It has been used with one agent tool,** by one owner.
- **The stakeholders page is the least tried.**
- **Nobody has measured what the wording of these pages does** to how an agent behaves.
- **No product-level result is claimed:** not speed, not quality, not cost. One project's public record holds its owner's own figures, and they are that owner's.

## How to add to this

Run a case and send the row, failures included ([9-evals](../9-evals/README.md), [CONTRIBUTING](../CONTRIBUTING.md)). A table with a failure in it is believed.

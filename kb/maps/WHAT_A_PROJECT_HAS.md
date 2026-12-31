# What a project has, and when

*A map of the framework's own knowledge base ([index](../KB_INDEX.md)). It is the list to go down when a running project is read against the framework ([8-checks](../../8-checks/README.md#checking-the-project-against-the-framework)). It points to each part's own "Check it" list and doesn't repeat it.*

**For each line, the answer is one of four:**

- **In use, and kept:** say where it was seen.
- **In use, and drifted:** say what, and the fix or the question.
- **Not in use, and not needed yet:** say which "applies when" hasn't happened.
- **Not in use, and needed now:** say what happened that calls for it.

Nothing is set up just because it has a line here.

## From day one

| A project has | Applies when | Look at, in the project | The list to go down |
|---|---|---|---|
| A README that sends a reader to the knowledge base | Always | `README.md` | [0-start: check it](../../0-start/README.md#check-it) |
| The agent's instructions, short, with the Always and Never lists in the owner's hand | Always | `AGENTS.md` | [0-start: check it](../../0-start/README.md#check-it) |
| The product in a page, with who has a say and what each answers | Always | `docs/PRODUCT.md` | [1-lifecycle: check it](../../1-lifecycle/README.md#check-it) |
| Questions with a default, each answer a named person's | Always | `docs/QUESTIONS.md` | [5-decisions: check it](../../5-decisions/README.md#check-it) |
| A round that reads first, asks every time, and reports where things were seen | Always | The newest round's report | [2-ways-of-working: check it](../../2-ways-of-working/README.md#check-it) |
| Decisions, assumptions and lessons kept apart | Always | `kb/DECISIONS.md`, `kb/ASSUMPTIONS.md`, `kb/LESSONS.md` | [5-decisions: check it](../../5-decisions/README.md#check-it) |
| An index and a focus page that are true today | Always | `kb/KB_INDEX.md`, `kb/FOCUS.md` | [4-knowledge-base: check it](../../4-knowledge-base/README.md#check-it) |
| "Done" that says where it was seen, and an always-list nobody traded away | Always | The newest report; the thing itself | [7-quality: check it](../../7-quality/README.md#check-it) |

## As it grows

| A project has | Applies when | Look at, in the project | The list to go down |
|---|---|---|---|
| Estimates before the work, actuals after | Before the first build or draft | `docs/EFFORT.md` | [6-effort: check it](../../6-effort/README.md#check-it) |
| A phase for each product, and the owner's yes at each gate | There is more than an idea | `docs/PRODUCT.md`, `kb/DECISIONS.md` | [1-lifecycle: check it](../../1-lifecycle/README.md#check-it) |
| Numbered rules, each naming what checks it | An answer has settled how the product behaves | `kb/rules/` | [7-quality: check it](../../7-quality/README.md#check-it) |
| Maps | Things can't be found in a folder | `kb/maps/` | [4-knowledge-base: check it](../../4-knowledge-base/README.md#check-it) |
| A page of credentials by name | The project has met its first key or token | `kb/CREDENTIALS.md` | [the template](../../0-start/templates/CREDENTIALS.md) |
| Review pages, and a line saying what became of each remark | Someone who doesn't work in the files has a say | `docs/reviews/` | [stakeholders: check it](../../stakeholders/README.md#check-it) |
| Teams, one owner for each folder, notes and contracts | A second agent builds another part | `kb/WAYS_OF_WORKING.md`, the notes, the contracts | [3-teams: check it](../../3-teams/README.md#check-it) |
| Eval cases for the lessons worth testing | A rule keeps breaking, or a lesson has a next case | `evals/` | [9-evals: check it](../../9-evals/README.md#check-it) |
| A release checklist, then the outcome | A release or a publication is in sight | `docs/RELEASE_CHECKLIST.md`, `docs/OUTCOME.md` | [7-quality: check it](../../7-quality/README.md#check-it) |
| What is expected after this version: sustained as it is, or a next one | A product has been released | `docs/PRODUCT.md` | [1-lifecycle: check it](../../1-lifecycle/README.md#check-it) |
| A hub, pins and a release record | There are several repositories | The hub's index | [adapt: one team to many, check it](../../adapt/one-team-to-many.md#check-it) |
| The evaluation folder from preparation, linked from the kb's index | The project existed before it took up the framework | The evaluation folder; the kb's index | [0-start: evaluate before adopting, check it](../../0-start/preparing.md#check-it) |
| The framework's version, and when the project was last read against it | Always | The `Framework:` line of `AGENTS.md` | [UPGRADING.md](../../UPGRADING.md) |

## What the file check covers of this

`check_project.py` reads the files in seconds and covers part of each line above ([the table of checks](../../8-checks/README.md#the-file-checks)). Each part's "Check it" list says what a script can't see. Both are needed.

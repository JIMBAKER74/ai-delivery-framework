# What changed

Newest first. Each entry says what changed and what prompted it.

## Draft 0.1, December 2026

- From splitting one project into two:
  - **The check reads two id series.** When a project splits from another, the new one keeps the questions it brought and numbers its new ones with its own letters, so the two can't issue the same number on the same day. `--question-prefix FQ,Q` reads both; concerns follow (`C`, `FC`); a ledger row and a lesson may start with the project's letter (`FE12`, `FL-3`). A test file holds the questions layout.

- From the owner's request, and a product team's second and third rounds of review:
  - **Tools and scale:** a page on the delivery record (what was said, decided, changed and what it cost, and the links between them), six questions a project should be able to answer, and four ways to keep the record: by hand, with small scripts, with tools that exist, with one tool. What decides the level is scale, where the people are, and how much the owner wants to know. A tool helps; the framework doesn't depend on one.
  - **Ground rules:** the Always and Never lists are agreements that bind people and agents alike. On a running project they gather from the owner's answers.
  - **The always-list can differ by the kind of product,** with one owner's as an example: a public product that has to earn, a company's own website, an internal tool.
  - **Work is where the owner can see it:** on a branch pushed the day it's made. The check lists work that is on one machine only.
  - **Credentials by name:** a page that lists each one and where it's kept, never the value, read before any command is run.
  - **A hub's pin can be a statement of the release,** and for a product whose output is data, the release is the build that made the data.
  - **Whose a repository is, is asked,** not read from its history.
  - **A choice between tools starts with the needs,** and a list of needs is the agent's reading until the owner has answered each.
  - **A question or a concern is never put in a table.** The check fails one that is.
  - **A regulated product:** a first page.
- From three more teams' reviews (a live website kept by one team; a document project; a product with a hub, several repositories and one kept by someone else):
  - **A team that waits says so.** An owner of a fact can tell only the users it knows about. The waiting team sends a note the day the wait starts, and the focus page has a place for waits on a team or an event.
  - **A neighbour is not a team.** A part someone else keeps gets a contract and a named decider at the hub, and nothing added inside it.
  - **Several projects with one owner and no hub:** a short shape of its own. A fact two projects publish has one home, which the owner names.
  - **A hub names each repository's current branch,** and a copy pinned to a commit says so.
  - **Moving a project:** credentials in a remote's address or an environment file are masked and not carried over. A list for retiring a second copy of a repository.
  - **The knowledge base starts with the owner:** a few questions before anything is counted, the line each dense domain splits on, a blueprint the owner approves before maps are filled, mapping in batches, and asking instead of guessing between two places.
  - **The release gate covers the papers:** the README and kb describe the thing as released, and build-only papers are archived.
  - **The always-list has an example for a website.**
  - **The check reads a round from anywhere in a heading,** and no longer counts older questions under a plain heading as the newest round's. Three layouts are kept as test files.
- From the owner's review of the draft:
  - **It says what it is.** A framework: instructions for creating and running a project. It includes templates; it isn't one. Its status is "still being formalized". The evidence page is gone: the pages are offered as they are.
  - **Where a session starts.** Not from whichever instruction file an agent tool loads by itself: those rules assume one repository is one codebase, and they differ and change. The project's README points to the knowledge base, the knowledge base names and maps everything, and the first prompt names the files. A README template was added, and a check that the README points to the kb.
  - **No number the owner didn't set.** A question was treated as stale after two rounds, and the check failed a project on it. That threshold was never anyone's rule. Open questions are now counted, and reviewed with the owner: answered, asked again, or marked obsolete with the reason. A default says what the agent does meanwhile; it doesn't close a question. The length of the agent's instructions is reported, not failed.
  - **Evals are a part of the framework** (`9-evals/`): a case that can be replayed, a grader, a pass rate that's run again when something changes. Two cases ship with script graders. The agent tasks and the set-up test moved there from the checks page.
  - **Feedback.** `team_feedback/` is this repo's folder only, for notes from the teams that use the framework. One team keeps the pages and makes every change; teams send notes the way teams talk on any project.
- The first team review, from a project with a hub, several teams and several repositories. Sixteen contributions, each taken:
  - **Teams:** a takeover round when a team takes a folder someone else has been changing; reading another team's work to reuse it, as against reading it to build against it; a tool run against another team's product is a user of it; a suspended rule between teams has an end.
  - **Quality:** seen as whom; a copy made from the thing is checked itself; the place where the owner sees each product; an always-item that seems not to apply to one product is still listed for it.
  - **Ways of working:** the report is kept in the project (a rounds template); a standing yes for a named private act is a recorded decision and never covers a public place.
  - **Several repositories:** which of the nine files each repository keeps; moving a project is six steps, and paths to a neighbour live in one file.
  - **Effort, knowledge base, decisions:** nobody copies a figure between files; an agent's memory may be loaded by other teams' sessions; a note above old text doesn't change it.
  - **The check script:** a file it can't read fails and is never reported as empty; `--question-prefix`, `--since-round`, `--hub`, `--focus`, `--index`.
  - **Team feedback:** a `team_feedback/` folder in this repo, never committed. The public check stops if it is tracked.
- Starting a project: confirm in a fresh session that the agent loads its instructions. Prompted by a project whose `AGENTS.md` sat under a folder with another rules file and wasn't read.
- The first draft: the principles, the eight parts, the pages on adapting it, the templates and the check script. Written as instructions. Prompted by projects that were started from a published project record and had to work out what to copy from it.

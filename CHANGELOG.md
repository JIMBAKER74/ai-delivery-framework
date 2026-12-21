# What changed

Newest first. Each entry says what changed and what prompted it.

## Draft 0.1, December 2026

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

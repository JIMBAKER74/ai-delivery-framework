# The framework's knowledge base

**The framework is a set of reference pages, not something read once. This is how you find the page you need.**

*It has the same shape the framework asks a project to keep: an index, and maps. Last checked against the files December 27, 2026.*

## Start here

| If you are looking by | Read |
|---|---|
| A subject: decisions, effort, teams, checks | [By subject](maps/BY_SUBJECT.md): every page, template, script and case |
| Who you are: the owner, someone asked to answer or review, an agent, a team | [By role](maps/BY_ROLE.md) |
| A question: "what do I do when…" | [By question](maps/BY_QUESTION.md) |
| How your project is shaped: one person, several teams, documents, an existing project | [By way of working](maps/BY_WAY_OF_WORKING.md) |
| A file to copy | [Every template](maps/TEMPLATES.md) |
| Whether a running project still follows the framework | [What a project has, and when](maps/WHAT_A_PROJECT_HAS.md) |
| What a word means here | [GLOSSARY.md](../GLOSSARY.md) |
| What changed, and what a set-up project changes by hand | [CHANGELOG.md](../CHANGELOG.md), [UPGRADING.md](../UPGRADING.md) |

Setting a project up for the first time? Don't start here. Start with the [README](../README.md#quick-start) and [`0-start`](../0-start/README.md).

## The subjects

*One row each. Each is a folder with a page of instructions, and its templates beside it.*

| ID | Subject | Where | The question it answers |
|---|---|---|---|
| `START` | Setting up | `0-start/` | How do I set a project up, and what do I add later? |
| `STAKEHOLDERS` | Stakeholders | `stakeholders/` | Who has a say, and how do they see the work and speak into it? |
| `LIFECYCLE` | The lifecycle | `1-lifecycle/` | What phase is this work in, and what must be true before it moves on? |
| `ROUNDS` | Ways of working | `2-ways-of-working/` | How does a session run, and who does what? |
| `TEAMS` | Teams | `3-teams/` | When is the work split between agents, and how do they talk? |
| `KNOWLEDGE` | The knowledge base | `4-knowledge-base/` | Where does what we know live, and how is it kept true? |
| `DECISIONS` | Questions, decisions, rules, assumptions, lessons | `5-decisions/` | Who answers, who signs off, and how is each kept? |
| `EFFORT` | Effort | `6-effort/` | How is work estimated and measured? |
| `QUALITY` | Quality | `7-quality/` | What counts as done, and what is never traded away? |
| `CHECKS` | Checks | `8-checks/` | Are the project's files being kept? |
| `EVALS` | Evals | `9-evals/` | Does the agent do the right thing when it's put to the test? |
| `ADAPT` | Adapting it | `adapt/` | How does it change for documents, for many teams, for regulated work, for a project taken over, inside a company, and when files stop being enough? |
| `RESEARCH` | Research | `research/` | What has it delivered, how do others approach this, how has it been tested? |
| `REPOSITORY` | This repository | the top folder, `tools/` | The principles, the glossary, what is being worked on, how to contribute |

## Using it on a running project

A project takes up a few parts on day one and more as it grows. What it took up drifts. So the project is read against the framework again: at each gate, when it grows, when the framework's version changes, and on whatever cadence the owner sets. How, and what comes of it: [8-checks](../8-checks/README.md#checking-the-project-against-the-framework). The list to go down: [What a project has, and when](maps/WHAT_A_PROJECT_HAS.md).

Nothing is set up just because there is a page for it. A simple project stays simple.

## The rules of this kb

- **One home.** A practice is explained in one page. The maps point to it and don't repeat it.
- **Every page, template, script and eval case has a row** in [By subject](maps/BY_SUBJECT.md).
- **A map names a page and the section in it,** so a reader lands on the paragraph and not the top of a long page.

## Keeping it true

| When | What |
|---|---|
| A page, template, script or case is added, moved or removed | Its row in [By subject](maps/BY_SUBJECT.md), the same commit |
| A section is renamed | Every map that links to it |
| A new kind of reader or project turns up in a team's note | A row in [By role](maps/BY_ROLE.md) or [By way of working](maps/BY_WAY_OF_WORKING.md) |
| Before every commit | `python3 tools/check_kb.py`: every link and section resolves, and nothing is unmapped |

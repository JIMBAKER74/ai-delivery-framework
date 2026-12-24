# Tools and scale

## Purpose

Say what a project has to be able to answer about itself, and how much tooling it takes to answer it at each size.

The framework works with a text editor and git. A tool is worth adding when keeping the record by hand costs more than the tool would, or has started to fail. A tool makes the framework cheaper to keep. The framework never depends on one.

## The delivery record

Whatever it is kept in, a project run with agents has one record with four kinds of thing in it:

| Kind | What it is | Where it is, with files alone |
|---|---|---|
| **What was said** | The owner's words, the agents' questions and reports, the notes between teams | The questions file, the notes, the rounds. The agent tool also keeps its own record of each session, on one machine and in its maker's format |
| **What was decided and required** | Decisions, requirements, ground rules, assumptions | The decisions page, the product page, the agent's instructions, the assumption log |
| **What was changed** | Versions of the code and the papers | git |
| **What it cost** | Estimates and actuals | The ledger. The session records hold the tokens |

The links between them are what the record is for:

- from a change, to what was said that caused it;
- from a requirement or a rule, to the owner's words that made it one. A rule with no such words behind it is an agent's reading, and should look like one;
- from a piece of work, to its estimate, and to what it used;
- from anything that waits, to who it waits on.

A project that can follow those links can answer six questions. One that can't sets its goals by feel.

1. What waits on the owner, across everything, oldest first?
2. For this change, what was said that led to it?
3. Is this requirement the owner's words, or an agent's reading of them?
4. What did this feature cost, against what was estimated?
5. What is each team doing now, and is any work on one machine only?
6. What was released, when, from which versions, and on whose yes?

## Four ways to keep it

| | The record is kept | The links are made by | It suits | It starts to fail when |
|---|---|---|---|---|
| **1. By hand** | In files in git, as the rest of these pages describe | The agent, writing an id or a quotation | One owner, one machine, a few teams | Links are forgotten. The ledger is filled in from memory. An answer waits until someone opens a session |
| **2. With small scripts** | In the same files | Scripts that read the files, git, and the session records: a board of what waits, a report of where each repository stands, effort counted from the session records, the file checks | Several teams or repositories on one machine | Each project writes its own scripts. Nothing reaches a second machine by itself |
| **3. With tools that exist** | In files, plus one or more outside tools: a tracker kept in the repository, a recorder that ties an agent's session to its commit, a chat with a bridge to the agents | Each tool, for its own part | A second machine, or a second person | The tools don't share one record. The tie between a message, a piece of work and a version is still made by convention |
| **4. With one tool for the record** | In one record that holds all four kinds and their links. The pages people read are written from it | The tool, at the moment something is said or changed | Several machines; people who each direct their own agents; agents working at the same time; a record someone outside must be able to rely on | It becomes a project of its own, with its own effort |

Each level adds to the one below it. Files stay the form a person can read, and the form a project can go back to.

## What decides the level

Three things, and they don't move together.

- **Scale:** how many teams, repositories and agents at once. More of them means more links, and more of them missed by hand.
- **Where the people are:** one machine, several machines, or several people each with their own agents. A file reaches another machine only when someone pushes and someone else pulls. A message that has to arrive while the work is still in hand needs something to carry it.
- **How much you want to know:** some owners want the decisions and the result. Some want every change traceable to what was said, and effort by feature every week. Some have to be able to show an outsider. The more you want to know, the more has to be captured as it happens and not rebuilt afterwards.

| When this happens | Move up to |
|---|---|
| You can't say what waits on you without opening several files | Level 2: a board written by a script |
| The ledger's actuals are remembered, not counted | Level 2: effort counted from the session records |
| Work was found on one machine that nobody else could see | Level 2: the check that lists it |
| A second machine or a second person joins, and notes wait until someone pushes | Level 3 |
| An answer has to reach an agent while it still has the work in hand | Level 3 or 4 |
| You are asked "what was said that led to this change?" often, and each answer takes a search | Level 3 or 4 |
| Agents work at the same time on the same system | Level 4 |
| Someone outside has to be able to rely on the record | Level 4 |

## Choosing or building a tool

- **Needs first.** Who needs what, and why, before any tool is named ([5-decisions](../5-decisions/README.md)).
- **Look at what is already recorded.** The agent tool's session records and git together already hold most of what was said, what changed and what it used. A script that reads both may answer the question before anything new is installed.
- **Try what exists before writing your own,** on a scratch project with nothing real in it.
- **The repositories the teams have keep working** the day a tool is adopted.
- **A project can move to it and back.** The tool can write the framework's files from its record and read them in, and the file checks run on either.
- **Nothing that was said is edited.** A correction is a new entry that names the old one.
- **No secret enters it.** A record that is kept for good and copied to every machine makes a leaked credential permanent and copied. Check before an entry is written, not after.
- **Private unless the owner says otherwise.** A public repository carries at most an id that points into the record. It never carries the conversation.
- **The owner decides whose word directs an agent.** The tool enforces that. It doesn't decide it.
- **It doesn't depend on one maker of agents.**

## Set it up

1. The owner says which of the six questions they want answered, and how often.
2. Find where the agent tool keeps its session records, how long it keeps them, and whether anything copies them off the machine. They are the only full record of what was said.
3. Start at level 1. Move up when a sign in the table above appears, and write in `kb/DECISIONS.md` which sign it was.
4. At level 2, add scripts in this order: the file check, a board of what waits, the list of work on one machine only, effort from the session records. Keep them in the project's `tools/` folder, and give each a line in the kb's index.
5. Before level 3 or 4, write the needs as a list and have the owner answer each one.

## Keep it

- **The agent,** every round: runs the scripts before the report, and says in the report which answers were counted and which were remembered.
- **The owner:** says when a question from the list has started to matter, or has stopped.
- **Whoever keeps a tool:** checks, when it changes, that the files can still be written from it.

## Check it

- Pick a commit from last week. Can you find what was said that led to it? How long did that take?
- Pick a ground rule. Whose words is it, and where were they said?
- Were last round's actuals counted or remembered?
- Is any work on one machine only?
- If a tool holds the record: with the tool switched off, can a new session still find its way in from the files?

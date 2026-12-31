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

## Who looks at the record

The record is one thing. The people who look at it need different things from it, and none of them should have to move into another's tool to get theirs.

| Who | Needs to see | Where they already are |
|---|---|---|
| **The owner** | What waits on them, across everything, oldest first. What agents took their words to mean. Reports, outcome first. What the work cost | A conversation with an agent; a file; a phone |
| **An engineer** | The decisions and rules that govern the file in front of them. The piece of work their branch belongs to | Their own editor |
| **An agent** | What governs its task, in force and not replaced. What is open. The order of the work | Its instructions, and whatever interface it is given |
| **Someone outside** | What was decided and released, and on whose yes | A page they can open with nothing installed |

At level 1 the files are all four views. A tool earns its place when it gives each of these people their own view of the same record, where they already work. One that makes everyone open the same application has confused the record with the window onto it.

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
  - **Write what the trial has to answer before anything is installed,** each as a question with what would make it yes or no, and say what ends the trial early. **The owner's meaning of "ready" is asked and written down first.**
  - **Say what a claim about a tool rests on:** its page, its source, or seen running. A page can be wrong about its own code. A summary of a page is a fourth thing, and the weakest.
  - **Build or check out a named release, not the working branch.** Keep to one built commit; an update is a new look at what changed.
  - **A tool doesn't write to the agent's instructions, the agent tool's settings or the git hooks of a real project without the owner's yes.** Switch its set-up of those off first, see what it still does, then switch them on one at a time.
  - **Compare with what a team already gets from its files and scripts, not with nothing.** Pair the comparison with the same made-up case run with and without the tool.
- **The repositories the teams have keep working** the day a tool is adopted.
- **A project can move to it and back.** The tool can write the framework's files from its record and read them in, and the file checks run on either.
- **Nothing that was said is edited.** A correction is a new entry that names the old one.
- **No secret enters it.** A record that is kept for good and copied to every machine makes a leaked credential permanent and copied. Check before an entry is written, not after.
- **Private unless the owner says otherwise.** A public repository carries at most an id that points into the record. It never carries the conversation.
- **The owner decides whose word directs an agent.** The tool enforces that. It doesn't decide it.
- **It doesn't depend on one maker of agents.**

Ten more, from designing such a tool in December 2026 and from the owner's answers to that design. They have not yet been tried in one.

- **Who wrote it, and whose words they are.** Every entry says who is responsible for it and when, as version control does for a line of code. An answer, a yes and the order of the work are a person's. What an agent takes the owner to have meant is kept as the agent's reading, and shown as one. This is a clear record and some friction. It is not a lock: a tool can't make a false record impossible, and a project that needs one to be has a problem of trust that no tool settles. The project's own pages say that agents on it are straight about what happened, and raise a concern when they feel pulled to get round a rule.
- **One writer, one file, one series of numbers.** Two writers never add to the same file, and no two places issue the same id. Then a copy on another machine joins without a person resolving anything.
- **With no server, the repository is the only lock.** Whoever can copy a record can read all of it. What is private is decided by where it is written.
- **Presence says what to expect.** An agent with no session isn't away: it doesn't run until someone starts it. The tool can see that an agent is in the middle of a turn. Only the agent can say that it is free. A message has a state of its own: waiting, delivered, read. Nobody presumes an agent is available, and a message for one that isn't waits. Between machines a state is only as fresh as the last copy, and the tool says how old it is.
- **Other people's text reaches an agent as information,** with who wrote it. It is never passed on as an instruction.
- **A conversation is private until it is shared,** from its start or only from now on, and a message can be taken out. What was already copied elsewhere can be hidden and not recalled. The tool says so where sharing is switched on.
- **What is relevant is kept apart from what is allowed.** A session is given what its own space of work needs: one codebase, the codebases of a product, or several products. What it reads beyond that is counted, so the cost is seen.
- **Review by someone who isn't an engineer is a tool's job too.** A product owner or a stakeholder looks at a version of a requirement, a diagram or a screen, points at part of it, and what they say reaches the work. An approval names the version it was given for.
- **The knowledge base is served by domain.** A tool hands an agent the rules for the domain its work is in, shows how much has changed since each page was checked, and shows an agent that has stopped asking.
- **Borrow the window, build the record.** Editors, chat windows and the protocols between agents and editors exist, and they change fast. The record of what the owner decided is the part a project has to get right for itself.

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
- If a tool holds the record: pick a decision in it. Could an agent have written it without the owner's words behind it?

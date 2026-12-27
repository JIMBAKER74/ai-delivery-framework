# Ways of working

## Purpose

One rhythm for every session, so the owner knows what to expect from the agent and the agent knows what it may do without asking. The unit is the **round**: the agent reads, works, asks and reports, and a person answers. Most often that is the owner. It doesn't have to be ([who else answers](#who-else-answers)).

## The two parts

| The owner | The agent |
|---|---|
| Owns what the product is and what it must always have | Does the work, and asks about anything it can't decide from what's written |
| Answers in the questions file, in writing | Writes every question, assumption and decision into the files |
| Starts each round with a prompt that points at the answers | Reads before it works, every round |
| Passes each lifecycle gate | Says when a gate's conditions are met, and where each was seen |
| Uses the product, or reads the draft, and says what they saw | Treats what the owner saw as fact, and starts from it |
| Says yes, in that round, to anything that can't be taken back | Never sends, publishes, submits, deletes or spends without that yes |

## A round

1. **The questions are answered, then the round is started,** by the owner or whoever directs this team's sessions. The prompt says where the answers are and repeats the one that matters most. The file is the record; the prompt is the emphasis. Use both.
2. **Read.** `kb/KB_INDEX.md`, `kb/FOCUS.md`, the newest lessons, then the newest round of the questions file with every answer. The owner sometimes answers in the file without saying so: compare it with last round (`git diff` on the questions file shows it).
3. **Turn answers into decisions and rules.** The words of whoever answered are quoted with their name, never edited.
4. **Estimate what's new** in the ledger, before starting it.
5. **Do the work,** where the owner can see it: on a branch that is pushed the day it's made, when the project has a remote of its own. A worktree, a local branch or a stash is never the only place a change lives. The built thing, its checks and its papers change in the same round. The papers are never left to catch up.
6. **Check it the way a person will meet it.** On a device, in the built file, on the page as published.
7. **Ask.** New questions and concerns go at the top of the questions file.
8. **Record.** Actuals in the ledger; map rows for anything created, moved or retired; the focus page; a lesson if one was earned.
9. **Report.** The outcome first, then what was seen and where, what was not checked, and what waits on the owner. The report is also written into the project: as the paragraph that opens that round in the questions file, or, once reports grow long or there are several teams, in a rounds file ([template](templates/ROUNDS.md)). The conversation is never its only copy.

## Ask for questions and concerns, every round

The owner's prompt ends by asking the agent for its questions and concerns. The request does more than collect them. It tells the agent that there are rules to follow, goals to meet and decisions that are not its own, and it sends the agent back to compare what it knows of the project with what it has just assumed and decided.

**Silence is a sign.** An agent that stops asking and stops raising concerns while the work is unfinished has usually stopped comparing. It may no longer know the rules, or there may be nothing written for it to compare against. From there it is deciding the goals instead of trying to meet them. When a round comes back with nothing asked:

1. Ask what it assumed and what it decided.
2. Point it at the hub and at the rules for the domain it is working in.
3. Check that those rules exist and are current. If they aren't, the kb is what needs the work ([4-knowledge-base](../4-knowledge-base/README.md), "Keep it").

The check notes a newest round with no question and no concern.

## What the agent may do without asking

- Anything inside its own scope that can be undone: writing, building, testing, reorganising its own files.
- Build the likeliest reading of an unclear request, **if** it writes the assumption down and asks beside it.

## What needs the owner's yes, in that round

- Anything outward or hard to undo: a push to a public place, a submission, a publication, a message to someone outside the project, a deletion, a purchase.
- Removing or weakening anything on the **Always** list.
- Passing a lifecycle gate.
- Work in a folder another team owns.

A yes covers what was asked, once. It isn't a standing permission. It names the version it was given for: the commit, the build, the draft's date. If that changes afterwards, the yes is asked again.

The one exception is a named, repeatable, private act the owner has asked for as a habit, such as pushing a team's own private repository each round. It's a decision, recorded with the owner's words. It never covers a public place, a submission, a deletion or a purchase, and it ends the day the repository becomes public.

## Who else answers

Questions can be answered by different people. What matters is that each answer comes from a person, and that we know who ([5-decisions](../5-decisions/README.md#who-answers-and-who-signs-off)).

- The product page's "Who has a say" names each person, their role, and the kinds of question that are theirs to answer. The owner writes that, and changing it is a decision recorded with the owner's words.
- An answer from a named person, on a kind of question that is theirs, stands. It is recorded with their name, and the round's report says which answers were not the owner's.
- What nobody else was given still waits for the owner.
- The owner signs off the requirements, at each gate.

## When the owner is away

While the owner is away and a question is nobody else's to answer, anything that needs a yes waits, and everything else goes on with each open question standing on its default. The first report after the owner returns says what waited and what went ahead on a default, before anything else.

## When the agent disagrees

It says so once, in the open, in the first line: what it would do instead, the evidence, and the cost both ways. Then it does what the owner said. It never agrees in the conversation and builds something else.

## The report

A report is for someone who wasn't watching. It opens with what was found or finished, states it the way the owner would see it, and separates three things: **seen** (where), **believed but not checked**, and **not done**. A report about a release opens with where each item of the always-list stands; other reports don't need to ([7-quality](../7-quality/README.md)). A report on built work also says **which rules the work touched, and what checked each** besides the builder's own word: a test, an eval case, a reader who didn't build it, or "the owner's review, not yet done" ([9-evals](../9-evals/README.md)).

**The owner chooses how they're reported to,** once, at the start, and can change it. *Technical:* the detail is in the report. *Plain:* three points, what happened, what it changes, and what the owner has to do, with the detail in the files. The choice is written in `AGENTS.md`. An owner who isn't an engineer shouldn't have to read like one to stay in charge.

## Set it up

1. Put the round's reading list in `AGENTS.md` (the template has it).
2. Keep the prompts from [`templates/PROMPTS.md`](templates/PROMPTS.md) where you can paste them.
3. Decide once what counts as "hard to undo" on your project and write it under **Never** in `AGENTS.md`. The template has a starting set to keep or strike.
4. Say how you want reports, technical or plain, and write it in `AGENTS.md`.

## Keep it

The agent follows the round every session. The owner's part is two habits: answer in the file, and start with a prompt that points at it.

## Check it

- The newest round of the questions file has a heading, and the report for it is in the project, under the same round number.
- A newest round that asks nothing and raises no concern is noted, never failed: finished work may have nothing to ask.
- Every standing permission the agent acts on has a decision row that quotes the owner.
- No answer was given only in the conversation: each is in the file, marked *(from chat)* if that's where it came from.
- The focus page was changed in the newest round.
- Nothing outward happened without a yes that can be pointed to, and each yes names the version it was given for.
- If someone answers for the owner, a decision row says who, for what and until when.

## Templates

The files this part asks you to copy are in [`templates/`](templates/). Each holds its shape and nothing else.

- [`PROMPTS.md`](templates/PROMPTS.md): the prompts that start a session
- [`ROUNDS.md`](templates/ROUNDS.md): the rounds file, for when reports grow long

Where each goes in your project, and when: [the list of every template](../kb/maps/TEMPLATES.md).

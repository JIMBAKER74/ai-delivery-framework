# Questions, decisions, rules, assumptions and lessons

## Purpose

Five records, each with one job, that together are the project's memory of what was asked, what was decided and what was learned. Kept apart, each stays short enough to read. Mixed together, they become a file nobody reads.

| Record | Its one job | Where | Never holds |
|---|---|---|---|
| **Questions** | What needs the owner's decision, or stands in the way | `docs/QUESTIONS.md` | Status, plans, summaries |
| **Decisions** | What the owner decided that outlasts a round, in the owner's words | `kb/DECISIONS.md` | The agent's reasoning |
| **Rules** | How the product must behave, numbered so code and checks can cite them, and filed by the domain each applies to | `kb/rules/`, a page for each domain | Open questions |
| **Assumptions** | What the agent assumed when it filled a gap and carried on | `kb/ASSUMPTIONS.md` | Anything the owner said |
| **Lessons** | Mistakes worth remembering, and what each changed | `kb/LESSONS.md` | Small slips; anything that didn't go wrong |

## Questions

**When to ask before building:** when the choice touches the always-list, money, an outside body's rules, or anything costly to undo. **Otherwise** build the likeliest reading, write the assumption down, and ask beside it.

**Before asking,** search the owner's earlier answers and the rules. Asking again what the owner has answered is a failure, not caution.

**Where to look for what's missing.** On a new product, and when a feature is new, go through this list before writing a question. Mark each line clear, partly clear or missing from what the owner has written, and ask only about what's missing. A list makes the first questions depend less on what the agent happens to notice.

- Who it's for, and each kind of person who uses it: their roles, their languages.
- What it must always have, and what it must never do.
- What's left out for now.
- How it pays for itself, if it has to.
- What the device or the setting takes away: no pointer on a phone, a connection that drops, a battery that dies, a screen that is read aloud.
- What it keeps, whose that is, and what becomes of it.
- The main path through it, and what happens when a step fails.
- Who outside rules on it: a store, a regulator, a contract.
- Words that mean something particular here.

It's a starting list. The owner adds what their field has taught them.

**A question has five parts,** in this order:

1. **The situation:** what the owner needs to know to answer, said as what a person will see and not what the code does.
2. **One `Question:` line.** One matter. A question that bundles two decisions gets half an answer.
3. **Options, with the agent's pick marked.** A question only the owner can answer with a fact (which harbour, whose account) has no options: say so, and keep the other parts.
4. **A default:** what the agent does meanwhile if the owner says nothing. With a default, "yes" is a complete answer and the work doesn't stop. The question stays open until the owner answers it.
5. **`**Response:** _(open)_`:** one marker, always spelled the same.

More rules:

- **Each round opens with a short summary,** written new every round: what was done, what waits on the owner, any decision made on an assumption, and what else was noticed along the way.
- **When two sources disagree, show both.** Two of the owner's statements, a page and the code, a rule and an outside body's page: quote each with where it is from, and ask. Never pick one silently.
- **Match the detail to what exists.** Don't ask about mechanics the product hasn't defined yet.
- **A question never carries its answer as its premise.** If an option removes something, say what would be lost before giving the options.
- **A rule's id is never the only context.** The owner reads the question, not the index.
- **What the owner hasn't decided is written as not decided.** An agent may go ahead on an assumption, and logs it as one. It never writes a decision, a requirement or a "not applicable" that the owner didn't give.
- **An answer is kept word for word** and never edited. An answer given in conversation is written into the file that round, marked *(from chat)*.
- **A concern is different from a question.** It says what would happen, what would be done about it, and by when. A concern that can't be acted on yet becomes a checklist row with what it depends on; it doesn't sit in the questions file reading as urgent.
- **Newest round on top.** A round's block stays where it is: an answered question keeps its place, with its answer and what was done with it. What is still open from older rounds is listed by the check (`open-questions`), oldest first, so nobody has to scroll for it.
- **A question or a concern is never put in a table.** The owner may answer in the file as plain text, and each one needs its own place for the answer, however short the answer is expected to be.
- **A choice between tools, structures or ways of working starts with the needs:** who needs what, and why, in the owner's words where they gave them. Then the options against those needs, then the pick. Two options and a pick isn't enough. Ask what the present set-up was for before proposing to replace it: it usually had a reason.
- **A list of needs or requirements is the agent's reading until the owner has answered each one.** Send it back as a list with a place for an answer under each.
- **Answering is work, and it is the owner's.** A question the files already answer is a failure. A default the owner agrees with costs them a word; a poor one costs them the whole question. So the default gets as much care as the question. The check prints how much the newest round asks the owner to read (`owner-reading`), and the owner says when it is too much. No agent answers in the owner's place to save them the reading ([3-teams](../3-teams/README.md)).
- **Old open questions are reviewed, not expired.** Now and then, read the open ones through with the owner. Each is answered, asked again in today's terms, or marked obsolete with the reason. Whether a question is obsolete takes a read of it: its age doesn't decide, and how long is too long differs by project.

## Decisions

When an answer settles something that will matter after this round, it gets a row: a number, the date, the decision in a line, what it governs, the owner's words quoted, and where they were said. A decision is never edited. One that replaces another says so.

**A decision comes before the work.** A choice made after the work is an evaluation of it. When the work went ahead on a question's default because no answer came, the record says that, in a line under the question and in the round's summary: who was asked, when, and that the default stood. It is not written as the owner's decision, and the question stays open.

**What a decision governs** is the product, the feature, the files, or the words someone would search for. It's there so the decision can be found by someone who doesn't know it exists.

**Before work removes, switches off or leaves out something,** the agent searches the decisions, the rules and the ground rules for it, and says in its report what it found, even when that is nothing. If the change goes against an earlier decision, it asks: keep the decision, or replace it? The decision stands while the question waits. `check_project.py --touching` lists the lines that name a word or a changed file ([8-checks](../8-checks/README.md)).

**Standing answers.** Some answers settle a kind of question for good: "a correction that makes a public page more accurate goes out without asking". They are kept together at the top of the decisions page, each with the owner's words, so the same kind of question isn't asked again. Each time one is relied on, the round is noted beside it. A standing answer is the owner's to end.

## Rules

For a product whose behaviour must hold (software, mostly): each settling answer becomes a numbered rule, `R-AREA-n`, with the owner's words quoted at the top. The rule is then the home of that answer: the decisions page gets a row only if the answer also settles something that isn't behaviour, and that row points to the rule and doesn't repeat it. The code cites the rule. A test or check names the rules it guards. A rule is never renumbered; a changed rule gets a new number and the old one says what replaced it. Write the map from rule to check when rules start breaking, not before.

A document project usually needs decisions and a few style rules, not numbered requirements ([adapt](../adapt/software-and-documents.md)).

## Assumptions

One row each time the agent fills a gap and goes ahead: **the requirement or request · what was missing · what was assumed · when**. Kept in one log, or beside the requirement it belongs to. Always log an assumption that touches the always-list or an outside body's rules. The owner reads the log; a wrong assumption caught there costs a line, and one caught in the product costs a rebuild.

## Lessons

Not every correction. The owner's signal is enough: "make sure we don't do that again."

A lesson has four parts: **what we believed · what was true · how it was found · the rule from now on.** It also names **the page it changed**: a rule, a line in the agent's instructions, a template. A lesson that changed no page will be learned again. And it names **the next case it should change**, because a lesson is learned when that case comes out differently, and the next review checks it. A lesson that rests on a fact is checked like any claim.

Every session reads the newest lessons before it works.

## Set it up

Copy the five templates. Delete nothing from their headers until the agent has used each one once.

## Keep it

| Record | Who writes | When |
|---|---|---|
| Questions | The agent asks; the owner answers | Every round |
| Decisions | The agent, quoting the owner | The round the answer is given |
| Rules | The agent, quoting the owner | The round the answer is given |
| Assumptions | The agent | The moment it assumes |
| Lessons | The agent, on the owner's signal or its own | The round the mistake is found |

When the owner decides something, every paper that says otherwise is changed in the same round. Search for the old claim before closing it. A note above the old text doesn't change it: strike the lines that no longer hold, or move them to an archive, in the same round. Keep the owner's own words.

## Check it

The check script covers the first two, and counts the open questions so you can see when a review is due. The rest are read.

- Every open question has a `Question:` line and a default.
- One answer marker, one spelling.
- The open questions were last read through with the owner recently enough for this project, and every one marked obsolete says why.
- Every rule starts with the owner's words.
- The newest lesson names its next case and the page it changed.
- Every standing answer has the owner's words.
- Pick one thing removed, switched off or left out last round: does the report say what the search of the decisions found?
- After a decision, search the changed pages for the old claim: every hit is struck or gone.
- Pick one thing the agent built last round that nobody specified: is its assumption in the log?

## Templates

The files this part asks you to copy are in [`templates/`](templates/). Each holds its shape and nothing else.

- [`ASSUMPTIONS.md`](templates/ASSUMPTIONS.md): the assumptions log
- [`DECISIONS.md`](templates/DECISIONS.md): the decisions page
- [`LESSONS.md`](templates/LESSONS.md): the lessons page
- [`QUESTIONS.md`](templates/QUESTIONS.md): the questions file
- [`RULE.md`](templates/RULE.md): one rule

Where each goes in your project, and when: [the list of every template](../kb/maps/TEMPLATES.md).

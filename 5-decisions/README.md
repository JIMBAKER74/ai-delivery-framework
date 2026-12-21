# Questions, decisions, rules, assumptions and lessons

## Purpose

Five records, each with one job, that together are the project's memory of what was asked, what was decided and what was learned. Kept apart, each stays short enough to read. Mixed together, they become a file nobody reads.

| Record | Its one job | Where | Never holds |
|---|---|---|---|
| **Questions** | What needs the owner's decision, or stands in the way | `docs/QUESTIONS.md` | Status, plans, summaries |
| **Decisions** | What the owner decided that outlasts a round, in the owner's words | `kb/DECISIONS.md` | The agent's reasoning |
| **Rules** | How the product must behave, numbered so code and checks can cite them | `kb/rules/` | Open questions |
| **Assumptions** | What the agent assumed when it filled a gap and carried on | `kb/ASSUMPTIONS.md` | Anything the owner said |
| **Lessons** | Mistakes worth remembering, and what each changed | `kb/LESSONS.md` | Small slips; anything that didn't go wrong |

## Questions

**When to ask before building:** when the choice touches the always-list, money, an outside body's rules, or anything costly to undo. **Otherwise** build the likeliest reading, write the assumption down, and ask beside it.

**Before asking,** search the owner's earlier answers and the rules. Asking again what the owner has answered is a failure, not caution.

**A question has five parts,** in this order:

1. **The situation:** what the owner needs to know to answer, said as what a person will see and not what the code does.
2. **One `Question:` line.** One matter. A question that bundles two decisions gets half an answer.
3. **Options, with the agent's pick marked.**
4. **A default:** what happens if the owner says nothing. With a default, "yes" is a complete answer, and a question nobody gets to closes itself.
5. **`**Response:** _(open)_`:** one marker, always spelled the same.

More rules:

- **Match the detail to what exists.** Don't ask about mechanics the product hasn't defined yet.
- **A question never carries its answer as its premise.** If an option removes something, say what would be lost before giving the options.
- **A rule's id is never the only context.** The owner reads the question, not the index.
- **An answer is kept word for word** and never edited. An answer given in conversation is written into the file that round, marked *(from chat)*.
- **A concern is different from a question.** It says what would happen, what would be done about it, and by when. A concern that can't be acted on yet becomes a checklist row with what it depends on; it doesn't sit in the questions file reading as urgent.
- **Newest round on top.** Answered items move down, so the top of the file is what's open.

## Decisions

When an answer settles something that will matter after this round, it gets a row: a number, the date, the decision in a line, the owner's words quoted, and where they were said. A decision is never edited. One that replaces another says so.

## Rules

For a product whose behaviour must hold (software, mostly): each settling answer becomes a numbered rule, `R-AREA-n`, with the owner's words quoted at the top. The code cites the rule. A test or check names the rules it guards. A rule is never renumbered; a changed rule gets a new number and the old one says what replaced it. Write the map from rule to check when rules start breaking, not before.

A document project usually needs decisions and a few style rules, not numbered requirements ([adapt](../adapt/software-and-documents.md)).

## Assumptions

One row each time the agent fills a gap and goes ahead: **the requirement or request · what was missing · what was assumed · when**. Kept in one log, or beside the requirement it belongs to. Always log an assumption that touches the always-list or an outside body's rules. The owner reads the log; a wrong assumption caught there costs a line, and one caught in the product costs a rebuild.

## Lessons

Not every correction. The owner's signal is enough: "make sure we don't do that again."

A lesson has four parts: **what we believed · what was true · how it was found · the rule from now on.** It also names **the next case it should change**, because a lesson is learned when that case comes out differently, and the next review checks it. A lesson that rests on a fact is checked like any claim.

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

The check script covers the first three. The rest are read.

- Every open question has a `Question:` line and a default.
- One answer marker, one spelling.
- Fewer than one open question in ten is more than two rounds old.
- Every rule starts with the owner's words.
- The newest lesson names its next case.
- After a decision, search the changed pages for the old claim: every hit is struck or gone.
- Pick one thing the agent built last round that nobody specified: is its assumption in the log?

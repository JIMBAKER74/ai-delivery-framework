# Taking over a project whose requirements aren't written

*A first page, written from reading one running project against the framework before it was adopted. It hasn't been used on a project yet. Expect it to change.*

## Purpose

Some projects arrive with a history and no requirements. Someone else started them. What the product must do is spread across the code, its tests, its settings, the previous owner's plans and notes, tickets, and answers given to agents in earlier rounds. Some of it was never written at all.

The framework's other pages assume the requirements come from the owner's answers. On a project taken over, most of what the product does was decided before the owner arrived, by people who may no longer be asked. If those decisions are copied into rules as they are, the agent has written requirements nobody on the project gave. If they are ignored, the first rounds ask the owner about things that were settled long ago, and the owner pays for it in reading.

This page is how to recover them: gather each candidate with where it came from, keep what the thing does apart from what someone wanted, and have the owner confirm them in batches small enough to read.

It adds to "Adopting it on a project that's already running" in [0-start](../0-start/README.md). It doesn't replace it.

## The kinds of source, and what each is worth

Every recovered requirement says where it came from. The kind decides what it can become without a question.

| Kind | Example | What it is until the owner answers |
|---|---|---|
| **The owner's words** | An answer in the questions file, a goal the owner wrote | A requirement, if it settles behaviour. It needs no recovery: make it a rule ([5-decisions](../5-decisions/README.md)) |
| **A previous owner's words** | Their plan, their answers to an earlier agent, a ticket they wrote | Their decision, kept as theirs. Not the owner's sign-off |
| **A stakeholder's words** | Remarks from the people the product is for: a feedback page, a review | A remark, kept as theirs, and a question to whoever answers that kind ([stakeholders](../stakeholders/README.md)) |
| **A paper nobody signed** | A design note, a contract between parts, a generated summary | A reading of what someone meant. It may be an agent's |
| **The built thing** | What the code does, what a test asserts, a setting's value | A fact about what the product does now ([P4](../PRINCIPLES.md#p4)). Not a fact about what it must do |
| **An outside body** | A company control, a regulator, a platform's rules | Its own text, quoted with the date it was read. What applies is the owner's to say ([regulated work](regulated-work.md)) |
| **Nothing** | A gap no source covers | A question, from "where to look for what's missing" ([5-decisions](../5-decisions/README.md)) |

**A test is evidence of somebody's intent, not of the owner's.** A test that asserts a behaviour says that someone once wanted it. It is the strongest kind of "built thing" row and still waits for the owner's word.

**Where two sources disagree,** both are kept, each with where it came from, and the row is a question. The built thing doesn't win because it runs, and the plan doesn't win because it was written first.

## Set it up

1. **Write who decided before.** In `docs/DISCOVERY.md`: the previous owner or team, by name and role; whether they can still be asked; and the date the current owner took over. Ask the owner to confirm it. Whose a project was is asked, not read from the commits ([3-teams](../3-teams/README.md)).
2. **List the sources** in `docs/DISCOVERY.md`, each with its kind from the table above: every plan, contract, questions file, ticket list, rule file, test suite, settings file and code comment that states a rule. Look **outside the repository** too: the tracker's tickets and their acceptance criteria, the wiki's pages, and documents the owner can supply if asked, read through whatever connections the agent has, read-only. Mark each source by its **currency**: current, partly (name the part), or overcome by events (name the event) ([preparing](../0-start/preparing.md), step 6).
3. **Draft the register** from the [template](templates/RECOVERED_REQUIREMENTS.md), in `docs/` (or in the evaluation folder, during preparation). One row per thing the product must do or must never do, said as what a person will see. Each row names its source, its kind and its currency, and quotes the source's words where it has words. A row from a source overcome by events stays, marked OBE: it says what was once wanted, and the owner may want it still. Where the built thing was looked at, say what was seen and where. Don't merge rows that came from different sources until the owner has answered.
4. **Measure it before asking anything.** Count the rows by domain and by kind, and tell the owner the size: how many rows, how many conflicts, how many have only the built thing behind them. The owner chooses the order and the size of each batch. The default order: what the product must always have and never do; then what holds a goal on the focus page; then the rest by domain.
5. **Send each batch as questions,** in the questions file, in the template's shape. A batch of rows that agree, from one domain, can be one question: the rows listed, each with its own place for an answer, and the default "keep as written". A conflict is always its own question, with both sources quoted.
6. **Turn each answer into the place it belongs.** A row the owner keeps becomes a rule in `kb/rules/`, quoting the owner's answer and citing the source it was recovered from. A previous owner's words are quoted as theirs, under the owner's. A row the owner changes becomes a rule in the new words. A row the owner drops is marked dropped, with the answer. The register is updated in the same round.
7. **Carry earlier decisions as inherited.** A decision the previous owner made that isn't behaviour goes into `kb/DECISIONS.md` marked **inherited**, with their words, their name and where they said it. It holds as it did, and is reconfirmed by the owner when the work touches it or at the next gate, whichever comes first. Inherited isn't signed off.
8. **Close the register** when every row is a rule, dropped, or "not decided" with its question's number. Then archive it, or keep it as the record of the starting point beside `docs/DISCOVERY.md`. It is never a second home for a rule.

## Keep it

- **The agent:** a row the day a source is found; the register in the round an answer arrives; an assumption logged when work goes ahead on an unconfirmed row ([5-decisions](../5-decisions/README.md)).
- **The owner:** chooses the batches, answers them, and says when a batch is too large.
- **Until the register is closed,** each round's report says how many rows are still unconfirmed, and how many the round's work relied on.

## Check it

- Pick a rule written since the takeover. Does it quote the current owner, and does it name the source it was recovered from?
- Is any rule backed only by the built thing, with no person's words? It should still be a row in the register.
- Is any inherited decision written as the owner's? It shouldn't be.
- Pick a conflict in the register: are both sources quoted, and is there a question for it?
- Does `docs/DISCOVERY.md` say who decided before, and has the owner confirmed it?
- How many rows are still unconfirmed, and did last round's report say so?

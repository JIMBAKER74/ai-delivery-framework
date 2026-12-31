# The lifecycle

## Purpose

Say what phase a piece of work is in, and what must be true before it moves to the next. Without this, a prototype becomes the product by accident, an early idea becomes a requirement nobody chose, and "nearly done" has no meaning.

The phases apply to each **product** (or each deliverable in a document project), not to the project as a whole. One product can be in release while another is still a prototype.

## The phases and their gates

| Phase | What happens | It's ready to leave when |
|---|---|---|
| **1. Discover** | The agent reads what exists and asks. Nothing is built | The product is written in a page, with its always-list, its never-list and its not-yet list. The first round of questions is answered, or the owner has said the defaults stand. (A question nobody answered stays open; the work may go on by its default, and the gate still waits for the owner's word) |
| **2. Prototype** | The cheapest version that shows the idea working. Requirements are still moving | The owner has used it, or read it. Every piece is marked **required** or **under consideration**. What was learned is in the product page |
| **3. Estimate** | The work is split by product and feature, and each piece gets points | Every required piece has an estimate. The owner has cut or kept each piece under consideration. If there's a date, it's the owner's |
| **4. Build** | Rounds of work. Answers become rules; rules get checks | Every required piece is seen working by someone other than the agent that built it. Every rule the work touched names what checked it, and that check was run. No open question holds the release |
| **5. Release** | The checklist, in the order it can be done. Submission, review, publication | It's live where it was meant to be, and the first sign of real use has been seen arriving. The README's first paragraph and the kb describe the thing as released, and papers that served only the build are moved to an archive |
| **6. Operate and iterate** | The released version is sustained: maintenance, updates, faults, what the data and the people who use it say. And the owner says whether a next version is expected | (A product in use doesn't leave. An update goes back through 3 to 5. A next version is new work, and starts again at the phase it needs: [after a release](#after-a-release-operate-and-iterate)) |

**Before the first phase:** an evaluation, which decides whether and how the framework is taken up ([evaluate before adopting](../0-start/preparing.md)). A few lines on a new project; a folder of its own on one that already exists. It belongs to the project, not to a product, and it has one gate: the owner's yes to adopt. A product it finds already built enters at the phase it is really in, which the owner says.

For a document project the same phases read: gather and ask · a first draft or outline · plan the pieces · write and review · publish · correct, update and revise ([adapt](../adapt/software-and-documents.md)).

## After a release: operate and iterate

A release finishes a version. It doesn't settle whether the product is finished. Sometimes it is done. Sometimes only that version is done, and the next is expected. Both expectations turn out wrong often enough to plan for. A next version that everyone intended never comes. A product that was meant to be finished gets another version, because the people who use it ask for one.

**Operating is sustainment, and sustainment is work.** A released product is never static, whether or not another version follows. What it runs on changes, faults arrive, the things it depends on age, and the people who use it keep asking. "Done" can describe a version. It doesn't describe the upkeep.

So at the Release gate the owner says which is expected, and the product's line records it: **sustained as it is**, or **a next version is expected**, with what is known of it. That is an expectation and no promise. Whichever it is:

- **Every version is left whole.** What was put off is on the "not yet" list as not built. Nothing that is live, and nothing in the README, leans on a version that hasn't started. If the next version never comes, what shipped still stands on its own.
- **A product with no next version planned is still sustained, and is left so that work can start again.** Its kb is true, its focus page says what upkeep is in flight, and its outcome is written. When a version nobody planned is asked for a year later, a new session starts from those pages.
- **Sustainment is done in rounds too.** A fault, an update or a piece of maintenance is estimated, built and released like any other piece (phases 3 to 5), and the always-list is checked again in what goes out.
- **What the people who use it ask for arrives as remarks and becomes questions to the owner** ([stakeholders](../stakeholders/README.md)). A request becomes a requirement when the owner says so. Demand is a reason to start a next version; whether it starts is the owner's decision.
- **A next version is new work with its own gates.** It starts at Discover when what is wanted isn't known yet, and at Estimate when it is. It has its own line in the product page, its own pieces in the ledger, and its own outcome. The released version stays in this phase while the next is built, so one product can be operating at one version and in Build at the next.

## Set it up

1. In `docs/PRODUCT.md`, give each product a line: its name and its phase.
2. In the effort ledger, mark each piece required or under consideration from the prototype on.
3. When a product is ready to leave a phase, the agent says so in its report and lists the gate's conditions with where each was seen. The owner says yes or no. A gate is the owner's decision, and passing it is the owner's sign-off of the requirements as they stand: the product page and the rules, whoever gave each answer ([who answers](../5-decisions/README.md#who-answers-and-who-signs-off)). Where the owner has made a stakeholder's yes a condition, the gate's conditions list it, with their words ([stakeholders](../stakeholders/README.md)).
4. **A gate is a trigger for the checks of the requirements.** Before the agent says a product is ready to leave Build or Release, the checks its rules name are run again, by something other than the agent that built the work ([9-evals](../9-evals/README.md)). The owner's own review comes after, and is not replaced by them.
5. **At the Release gate, the product's line says what is expected after this version:** sustained as it is, or a next version, with what is known of it ([after a release](#after-a-release-operate-and-iterate)).

## Keep it

- **The agent** updates the phase line the round the owner passes a gate, and never moves it on its own.
- **A prototype's code or text may be kept or thrown away.** Say which at the gate. Kept work is then held to the build phase's standard, including its checks.
- **New scope after the estimate** is flagged the round it appears, with its points, and goes in as required or under consideration like anything else.
- **Waiting is not a phase.** Time spent waiting on a review or an answer is recorded apart from effort ([6-effort](../6-effort/README.md)).

## Check it

- Every product in `docs/PRODUCT.md` has a phase.
- No piece of work in the build phase lacks an estimate.
- Nothing is in release with an open question marked as holding it.
- The last gate passed has the owner's yes written in `kb/DECISIONS.md`.
- After each release, read the README's first paragraph beside the delivered thing. Does it describe what is live, or what was planned?
- Every released product's line says what is expected after this version: sustained as it is, or a next one.
- A released product with no next version planned still has upkeep: is it estimated and recorded like other work?
- Nothing that is live depends on a version that hasn't started.
- A next version under way has its own line, with its own phase.

## Templates

The files this part asks you to copy are in [`templates/`](templates/). Each holds its shape and nothing else.

- [`PRODUCT.md`](templates/PRODUCT.md): the product in a page

Where each goes in your project, and when: [the list of every template](../kb/maps/TEMPLATES.md).

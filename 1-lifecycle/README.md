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
| **6. Operate** | Updates, faults, what the data shows | (It doesn't leave. Each update goes back through 3 to 5) |

For a document project the same phases read: gather and ask · a first draft or outline · plan the pieces · write and review · publish · correct and update ([adapt](../adapt/software-and-documents.md)).

## Set it up

1. In `docs/PRODUCT.md`, give each product a line: its name and its phase.
2. In the effort ledger, mark each piece required or under consideration from the prototype on.
3. When a product is ready to leave a phase, the agent says so in its report and lists the gate's conditions with where each was seen. The owner says yes or no. A gate is the owner's decision, and passing it is the owner's sign-off of the requirements as they stand: the product page and the rules, whoever gave each answer ([who answers](../5-decisions/README.md#who-answers-and-who-signs-off)). Where the owner has made a stakeholder's yes a condition, the gate's conditions list it, with their words ([stakeholders](../stakeholders/README.md)).
4. **A gate is a trigger for the checks of the requirements.** Before the agent says a product is ready to leave Build or Release, the checks its rules name are run again, by something other than the agent that built the work ([9-evals](../9-evals/README.md)). The owner's own review comes after, and is not replaced by them.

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

## Templates

The files this part asks you to copy are in [`templates/`](templates/). Each holds its shape and nothing else.

- [`PRODUCT.md`](templates/PRODUCT.md): the product in a page

Where each goes in your project, and when: [the list of every template](../kb/maps/TEMPLATES.md).

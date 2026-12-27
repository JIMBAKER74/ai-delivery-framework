# Stakeholders: a view and a voice

*New in version 1.0.0. It is written from how the first projects worked with a planning partner who reads the papers, with testers, and with outside reviewers. Tell us how it goes with yours ([CONTRIBUTING](../CONTRIBUTING.md)).*

## Purpose

Most ways of working with AI agents put one kind of person at the gate: someone who can read a change to the code approves it. The people the product is for, the people who pay for it, and the people who have to live with it see the result when it is finished, if they see it at all.

This page is how those people see the work while it can still change, and how what they say reaches the work as their own words. That is a **view** and a **voice**. It uses plain files, so it works today. A toolset that does more is being built ([what is being worked on](../ROADMAP.md)).

The owner still decides. A voice is not a vote.

## Who a stakeholder is

Anyone whose need the product has to meet, or whose yes it needs, and who doesn't direct the agents: a business partner, a client, a designer, a reviewer from another field, a tester, a member of the family the thing is for.

- **Not the owner.** The owner answers the questions and passes the gates. Several people who each decide is a different shape, and not covered yet ([one team to many](../adapt/one-team-to-many.md), shape 4).
- **Not an outside body that rules on the product,** such as a store or a regulator. What it decides about your own work is a fact ([7-quality](../7-quality/README.md)).
- **Not an agent.** No agent stands in for a stakeholder, and none says what one "would want". That is an assumption, and it is logged as one.

## A view

A stakeholder has to be able to follow the work without the repository, the agent or the history.

1. **What they read stands alone.** The product in a page, what is decided in the owner's words, what is open, and what is being asked of them. In plain words: what a person will see, not what the code does. An id is never the only context.
2. **It comes in a form they can open:** the rendered page, a PDF, a link to a running build. "It's in the repository" is not a view. With nothing installed, the ways that work today:
   - the review page pasted into an e-mail or a message, which is plain text and reads as it is;
   - the page printed to a PDF from any editor or browser that shows Markdown formatted;
   - the page read aloud or shown on a call, with the agent writing down what is said;
   - for a running build, the address or the device, with the steps to reach it.

   The owner carries the page out and the answer back. That is the cost of plain files, and it is the owner's time ([what is being worked on](../ROADMAP.md)).
3. **It names its version.** The commit, the build or the draft's date they are looking at, and what changed since they last looked. A yes they give is for that version ([ways of working](../2-ways-of-working/README.md)).
4. **It is small.** A person offered thirty things to approve stops reading them. Ask for the few that need them.

## A voice

1. **What they say is written down word for word,** with who said it and when, and marked as theirs. Said in conversation, it is written into their review page that round.
2. **A stakeholder's remark is not a requirement.** An agent that hears a confident sentence tends to build it. Instead it becomes a question to the owner: the remark quoted, what it would change, and the estimate. The owner's answer is the decision.
3. **Where the owner has given a stakeholder something to decide,** the product page says what, and their word there is a decision, recorded as theirs. If that is a yes before a release ("they have to be happy with it before it goes live"), it is a condition of the gate: the release checklist has a row for it, ticked with their words and the version they saw. The owner still passes the gate.
4. **Two stakeholders who disagree are both shown,** in their own words. Nobody picks one silently.
5. **They are told what became of it.** Each remark gets a line: decided how and by whom, changed where, seen in which version; or not taken, and why. A person who never hears back stops reviewing.

## Set it up

1. In `docs/PRODUCT.md`, fill in "Who has a say" ([template](../1-lifecycle/templates/PRODUCT.md)): each person by role, what they care about, what is theirs to decide, and how they see the work.
2. For each thing a stakeholder is asked to look at, make a review page from the [template](templates/REVIEW.md), in `docs/reviews/`. One page per stakeholder and subject.
3. Say in the page how to open the thing itself, in steps a person who has never seen the project can follow.
   - **How the answer comes back:** whatever way the person chose (a reply, a marked-up copy, a call). The agent writes it into the review page word for word, with who said it, when, and how it arrived.
4. Send it, or have the owner send it. Sending something outside the project needs the owner's yes ([ways of working](../2-ways-of-working/README.md)).

## Keep it

- **The agent** prepares the review page, writes down what came back word for word, turns each remark into a question for the owner, and fills in what became of it in the round the owner answers.
- **The owner** decides who is asked and when, sends the page, and answers the questions the remarks became.
- **The stakeholder** reads and says what they think. Nothing else is asked of them.

## Check it

- Every person in "Who has a say" has been shown the product at least once since the last gate, and the page says which version.
- Every remark in a review page has a line saying what became of it.
- No requirement, rule or decision cites a stakeholder's remark without the owner's answer beside it.
- Open a review page as the stakeholder would: without the repository. Can you tell what you are looking at, what changed, and what is being asked?

## What plain files don't do

- **Pointing.** A stakeholder can say "the second paragraph" or "the blue button". They can't point at it.
- **Telling them.** Nothing notifies a stakeholder that a page changed or that their remark was answered. Someone sends it.
- **One more page to keep true.** The review page is prepared by an agent, so it can drift from the thing it describes. Its version line is the guard.
- **Their time.** Reviewing is work for them as answering is for the owner. This page keeps it small. It doesn't make it free.

These are what the toolset is for.

## Templates

The files this part asks you to copy are in [`templates/`](templates/). Each holds its shape and nothing else.

- [`REVIEW.md`](templates/REVIEW.md): a review page for one stakeholder

Where each goes in your project, and when: [the list of every template](../kb/maps/TEMPLATES.md).

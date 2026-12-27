# The reverse test

*December 2026. See [how to read this](README.md#how-to-read-it).*

It is easy to judge other frameworks by the failures your own was built to prevent. This page does the opposite. It takes the kinds of failure that users of five other frameworks report in their public issue lists and discussions ([the BMAD Method, Spec Kit, OpenSpec, Superpowers and Agent OS](other-approaches.md)), and asks of each: what in this framework would meet it?

## In short

1. **Twenty-four kinds of failure.** Before version 1.0.0 this framework had a written answer to five, part of an answer to ten, and nothing for three. In three it shared the weakness. Three don't apply or haven't been tested.
2. **Where it was strong is where you'd expect:** the person's words are kept; "done" needs someone other than the builder; one page says what is active and what waits; decisions are recorded; work across several repositories has a hub and a gate.
3. **Where it was weak:** most of its answers are rules written in prose, and the one thing that checked an agent had followed them was the owner's own review. That review works. It has caught the worst failures on the projects this comes from. It is also the costliest check there is, and it was the only one. Version 1.0.0 adds checks that don't need the owner: a requirement becomes an eval ([9-evals](../9-evals/README.md)).
4. **Twelve of the failures changed something in version 1.0.0.** The second column below says what. A written answer is not a tested one: see [tests](tests.md).

## The failures, one by one

*"Before" is the draft this test was run on. "In 1.0.0" is what changed because of it. The failures are given by kind and not pinned to a project: each was reported in at least one of the five, and the point here is what this framework does about it.*

### The person's words and decisions

| # | The failure reported | Before | In 1.0.0 |
|---|---|---|---|
| 1 | What the person typed is not reliably kept | **Answered.** Answers and decisions are quoted word for word with where they were said. *Limit:* words said only in conversation are kept only when the agent copies them in | |
| 2 | Decision records were asked for and not provided | **Answered.** A decisions page, never edited | |
| 3 | A decision conflicts with a standing rule, or two planning documents contradict each other, and nothing says what to do | **Partly.** "When two sources disagree, show both." That tells an agent what to do when it notices. Nothing finds a contradiction, and a fresh reader found several in this framework's own first-day pages | The contradictions found were mended. Nothing finds the next one |
| 4 | The agent asks what the request had already answered | **Partly.** A rule: search the earlier answers first. No recorded test of it | The cost of answering is said plainly, and the check now prints how much the newest round asks the owner to read |

### What was planned reaching what is built

| # | The failure reported | Before | In 1.0.0 |
|---|---|---|---|
| 5 | Requirements written in planning were dropped before the building agent saw them | **Partly.** An answer becomes a numbered rule in the owner's words. Nothing showed a builder was given it | A rule names what checks it and when. The check lists rules that name nothing. A report says which rules the work touched |
| 6 | Items put off by a review were written down and never read again | **Partly.** A concern that can't be acted on becomes a checklist row. An item an agent itself put off had no place | Nothing is put off in a sentence: it gets a row on the focus page with what it waits on |
| 7 | A step overwrote an existing file | **Partly.** Overwriting the only copy needs the owner's yes. A rule, with no check | |

### Whether it is done

| # | The failure reported | Before | In 1.0.0 |
|---|---|---|---|
| 8 | "Done" reported without every case checked, or resting on boxes the agent ticked itself | **Answered.** Every required piece is seen working by someone other than the agent that built it; a ticked row says where; a yes names its version | The checks a rule names are run again at a gate, by something other than the builder |
| 9 | After the work, the plan still shows every box unticked | **Partly.** The check fails a ledger row that shipped with no actual. Other records have no such check | |
| 10 | Tests show a screen works, not that it looks or behaves well | **Partly.** Someone other than the builder sees it. Nothing on design review | A designer or reviewer is a stakeholder, with a view and a voice |

### Following the method at all

| # | The failure reported | Before | In 1.0.0 |
|---|---|---|---|
| 11 | Agents skip the method's steps | **Shared.** These steps are prose too. The owner's review catches a skipped step; nothing else did | Requirements become evals, with a trigger. Three more cases are written out, and each has its first recorded runs ([results](../9-evals/RESULTS.md)) |
| 12 | A check validates the structure and not the meaning | **Shared.** The file check reads files, not behaviour | A reader who didn't build the work is one of the three kinds of check. What the words meant still takes the person |
| 13 | Forceful wording makes newer models over-apply the rules | **Not tested.** These pages don't shout, and the ground rules are framed as agreements. Nobody has measured the effect of the wording | |

### Weight and cost

| # | The failure reported | Before | In 1.0.0 |
|---|---|---|---|
| 14 | Too much text for the person to review; too heavy for a small change | **Nothing.** Nothing counted what the owner is made to read, and the check asks a one-page prototype for nine files | The check prints the words the newest round puts in front of the owner. The nine files are still asked of a prototype: [being worked on](../ROADMAP.md) |
| 15 | Token cost high, or unknown until it is spent; an agent handing its task to copies of itself | **Partly.** Tokens are counted once per release, after the fact | Helper agents are started only on the owner's word, as a starting ground rule |

### Keeping the present true

| # | The failure reported | Before | In 1.0.0 |
|---|---|---|---|
| 16 | Specifications go out of date; a folder per feature reads as history, not as the product today | **Partly.** The knowledge base is "what is true now", kept apart from the history. Only the focus page's age is checked | |
| 17 | No record across sessions of what is active, blocked and next | **Answered.** The focus page, replaced every round, and a check that it is current | |

### More than one of anything

| # | The failure reported | Before | In 1.0.0 |
|---|---|---|---|
| 18 | One feature across several repositories | **Answered,** as written: a hub, contracts, one release gate | |
| 19 | Several agents at once; several people on a team | **Partly.** Several agents: teams, one owner for each folder. Several people who answer: each by name, with one owner signing off each product; kept by hand, and what the toolset is for | |
| 20 | Stakeholders who don't have the repository can't see the work | **Nothing.** | [A view and a voice](../stakeholders/README.md), with plain files. The newest page |

### Living with it over time

| # | The failure reported | Before | In 1.0.0 |
|---|---|---|---|
| 21 | Upgrading a project that is already set up strands its customised files | **Nothing.** No tagged versions, no page on moving | Versions are tagged, and [UPGRADING.md](../UPGRADING.md) lists what a kept project changes by hand |
| 22 | One or two people write nearly all of it | **Shared.** One owner, one team | |
| 23 | It doesn't work in one agent tool or another | **Doesn't apply, and not tested.** It installs nothing. It has been used with one agent tool | |
| 24 | Machinery of an engineering method breaks: merging per-change documents, extensions that don't compose | **Doesn't apply.** This framework leaves the engineering method out on purpose | |

## What we take from it

- **This framework keeps what the others lose:** the words, the decision, who saw it.
- **What made agents follow it on its first projects was the owner's review.** That is a real check, and it worked: the products shipped to their requirements ([what it has delivered](results.md)). It is also an expensive one. The change in version 1.0.0 is to put cheaper checks in front of it, not to replace it.
- **A written answer is not a tested one.** The first runs are recorded for five cases. Half of the "partly" lines above have no case yet, and would move, one way or the other, when they do.

## What was checked, and wasn't

- The failures come from agents' readings of the five projects' public issue lists and discussions, with a sample checked at the source by the team. The projects' own issue lists are the place to confirm any one of them.
- For each failure, this framework's pages and its check script were searched for what would meet it. Nothing was run: "answered" means a rule is written.

# Software projects and document projects

## Purpose

Say what changes when the thing being delivered is writing (articles, research, a data review, a grant application, a plan) and not a running product. The principles hold. What "the built thing", "seen" and "a test" mean is different, and a document project fails in its own ways.

## What stays the same

The round. Questions with a recommendation and a default. The owner's words kept as written. Assumptions logged. Estimates before the work. The knowledge base and its focus page. Nothing outward without the owner's yes.

## What changes

| | A software product | A document project |
|---|---|---|
| **The built thing** | Code that runs | The published text, and the data behind it |
| **Authority for what is true now** | The code, then the kb, then other papers | The source record (the data, the owner's words, the verified facts), then the kb, then drafts. A draft is never the authority for a fact |
| **Done means seen** | On a device, or read back from the built file | The figure recomputed from its script; the quote found word for word in its source; the page read as published; a second reader |
| **Rules** | Numbered requirements the code cites | The owner's decisions, and a short style and voice page. Numbered rules only where a claim must hold across many documents |
| **Tests** | Tests that name the rule they guard | Checks: figures agree from page to page; every link and path resolves; nothing private is in a public file |
| **The always-list** | Usually: analytics, crash reports, income | Usually: nothing published without the owner's yes; facts about a person only from a verified record; private material never in a public file; the owner's own voice |
| **Versions** | Branches and releases | Numbered drafts, and one file marked ready. Old drafts are kept, never edited |
| **A product, for estimating** | An app, a site, a service | A deliverable: an article, a review, a proposal, a public repository |
| **Release** | A build submitted and reviewed | Publication. It can't be taken back, so the yes is per item. A document sent to named readers (an application, a proposal, a submission) is released once for each reader: keep the copy exactly as sent, with who it went to and when, and give each a line in the outcome |
| **Operate and iterate** | Sustainment: maintenance, updates and faults. And the next version if there is one | Corrections, keeping every copy of a fact in step, and the next edition if there is one |

## How a document project fails

These are the failures to design against. Each one happened.

- **A phrase in a draft becomes a fact, and travels.** The agent writes a plausible line; a later session reads the draft as a source; the line appears in three more documents. So drafts cite, and the facts live in one data folder that drafts point to.
- **Scattered research contradicts itself.** The same count, taken twice by different rules, gives two numbers, and both get used. So research used by more than one document lives in one place, and a number has its rule and its script beside it.
- **A total isn't a description.** A count means nothing without what was counted, over what period, by what rule. Write the rule before quoting the number.
- **An absent record is read as an absent practice.** That something wasn't written down doesn't show it wasn't done. Ask the owner about their own experience before concluding from the files. Ask for the list, not the status: what exists, what is in use and by whom. A person asked how something is going answers about what worries them.
- **The reviewer has a stake.** An agent writing a piece that argues the method worked will review the method kindly. A review says what its author stands to gain, and starts with the findings that hurt the argument.
- **A review that reads only the conversation can't see the product.** Measure what was delivered before measuring what was said about it.
- **Private material leaks at publishing time.** Scrub on arrival: when a private record is copied in to be worked on, the names, addresses and identifiers come out then, not at the end.
- **A hypothesis gets attributed to the owner.** The agent names a thesis the owner never stated and then tests it. Quote the owner, or say "as I read it".
- **The questions file grows past use.** With no build to force decisions, open questions pile up. Defaults matter more here, and the focus page has to say which open questions hold a goal and which merely wait.

## Set it up

1. Use the same starting files. They can sit at the top of the folder: the folder itself is the papers, so there's no need for `docs/`.
2. In `PRODUCT.md`, the "products" are the deliverables. The always-list is the document one above, adjusted by the owner.
3. Make one **data folder**: every figure, with its rule, its script and its sources. Drafts cite it.
4. Give each deliverable its own folder: numbered drafts, its own research, and at most one file marked ready. Where several deliverables share facts, they can be generated from one source instead: the source is edited, the deliverables are rebuilt, and a check compares each with what the source writes. History is then the repository's, and the copies as sent are what is kept unedited.
5. Keep a **verified facts** page for anything about a person (dates, titles, numbers). The agent reads it and never re-infers.
6. **Mark every source for how it was read:** read whole, read as a summary, or refused. A claim that rests on a summary says so. Check a fetched record against its own date before counting it.
7. If anything will be public, set up the public check on day one and keep a private patterns file outside the public folder ([8-checks](../8-checks/README.md)).

## Keep it

- A fact that changes is corrected everywhere it appears in the same round. The map's "also used by" column says where to look.
- Some copies of a fact are on pages only the owner can edit: a profile, a listing, a biography. Each is a row in the map, marked as the owner's to change. When the fact changes, the focus page carries the text to paste, under what waits on the owner. Before a document is released, every other place its reader is likely to check the same facts is read as published.
- A draft is never edited after the next one exists.
- The data folder's figures are re-run, not re-typed, when their inputs change.

## Check it

- Pick one number from the newest draft: is its rule and script in the data folder, and does re-running it give the same number?
- Pick one quotation: is it in its source, word for word?
- Search the drafts for a fact stated without a pointer to the data folder.
- Run the public check on anything that will be published.

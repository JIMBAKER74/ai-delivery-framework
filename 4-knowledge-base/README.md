# The knowledge base

## Purpose

One place that says what is true now and where everything is, so a session starting cold finds its footing in a few minutes and the owner's focus isn't buried under daily work. Without it, a long project's context rots: the agent works from what's nearest, and what matters to the owner drifts out of view.

The knowledge base (`kb/`) holds the current truth. It doesn't hold questions, drafts, plans or history.

It is also how a session finds its way in. An agent tool assumes it's standing in one codebase and guesses the rest. The kb replaces the guess: it names the project's structure, its documents, its codebases and the other repositories it touches, and maps each. The project's README points to it, and the owner's first message points to it. Nothing depends on which instruction file a tool happens to load.

This repository keeps one for itself, in the same shape: [`kb/KB_INDEX.md`](../kb/KB_INDEX.md), with maps by subject, role, question and way of working.

## Why it works

**A rule doesn't have to be in an agent's context all the time. It has to be easy to find, easy to read and easy to understand at the moment the work touches it.** An agent already knows how to behave in general. What it can't know is this project's rules, and on a project of any size it can't hold all of them at once.

Work falls into a domain, or two. The rules for the whole project are few, and the rules for one domain are short. Together they can be read at the start of a piece of work, and again whenever the agent is unsure. That is what the index and the maps are for: they take a session from "what am I working on" to "these are the rules for it" in two steps.

Three things follow.

- **A rule is filed with the domain it applies to.** `kb/rules/` holds a page for each domain that has rules, and the domain's map links to it. Only a rule that applies to every piece of work goes in the file every session reads. A rule declared to apply everywhere, when it applies in one place, is read by every session and kept by none.
- **Rules fade, and that is expected.** After a long session, or after the agent tool shortens the conversation, an agent keeps most of what it knew and loses some of the exactness. Reading the hub and its domain's rules again takes a minute. An agent that is asked for its questions and concerns ([2-ways-of-working](../2-ways-of-working/README.md)) finds that it needs them.
- **A smaller model can do careful work this way.** It can follow a rule it is handed, where it could not have kept every rule in mind.

None of this works on a kb that is out of date. Keeping it is part of the project's work: see "Keep it".

## The parts

| File | Its one job | Changes |
|---|---|---|
| `kb/KB_INDEX.md` | The hub. What this project is, the domains, where to look for what, and the rules for keeping the kb | Rarely |
| `kb/FOCUS.md` | What matters now: the owner's goals in the owner's words, what holds each, what waits on the owner | Every round |
| `kb/maps/<DOMAIN>.md` | Where things are in one domain: a row per folder or file that matters | When a file is created, moved or retired |
| `kb/DECISIONS.md` | What the owner decided that outlasts a round, with the words | When it happens |
| `kb/rules/<DOMAIN>.md` | The rules for one domain, numbered, each quoting the owner. The domain's map links to it | When an answer settles how something must behave |
| `kb/LESSONS.md`, `kb/ASSUMPTIONS.md` | See [5-decisions](../5-decisions/README.md) | When it happens |
| `kb/how_to/` | Methods worked out once: how to build, release, test on a device | When a method is worked out or changes |

## Set it up

Don't fill a map until the owner has approved the blueprint (step 6). A map drawn before the domains are understood has to be redrawn.

1. **Ask the owner first.** A few questions at a time, before anything is counted or mapped: what they come to the kb for (finding a file fast, checking that something was done, running the project, pulling knowledge together); which domains they think they have; and roughly how big each is.
2. **List the domains and measure them.** A domain is a body of content with one owner: a product's code, the research, the marketing, the resumes. For each, count the files and note how deep the folders go. Expect them to be uneven: one may hold a thousand files and another six. Compare the count with the owner's list. Where they differ, ask: neither replaces the other.
3. **Decide the depth each domain needs, and the line each dense one splits on.** A sparse domain is a few rows in the hub. A dense one gets its own map. A very dense folder inside it keeps its own `README.md` index where it sits, and the map points to that. Depth follows the content; don't force every domain to the same number of levels. A dense domain splits by date, by process, by client or entity, by topic, or by stage. The owner chooses the line, domain by domain.
4. **Decide who owns each domain,** and write it in the hub's table. One owner each. Ask how the domains meet in daily work, and how something that belongs to two is handled: the default is one home with cross-references (the rules below). The owner confirms that, or writes their own tie-breaker.
5. **Give the domains IDs.** A short code for the domain, then a node for each level it needs: `APP.PAY`, `DATA.P2`, `JOB.P.273`. Use a number the folder already uses where there is one. IDs are for pointing from one domain to another, in a question, a note or a map. Inside its own folder a file is just its path.
6. **Show the owner the blueprint, and wait for their yes:** the domain table, the ID scheme, the top two or three levels of each domain, and the map's columns. Nothing is filled in before it.
7. **Write the hub** from the [template](templates/KB_INDEX.md): the domain table, the start-here table, the rules below.
8. **Write a map for each dense domain** from the [template](templates/MAP.md). One row per thing someone would look for: its ID, what it is, its path, its state, and who else uses it. Write paths in backticks so the check can read them. Map a dense domain a batch at a time. Something that could sit in two places goes to the owner as a question, not into the nearer row. When a node gets crowded, propose a split.
9. **Write the focus page** from the [template](templates/FOCUS.md). Use the owner's words for the goals, quoted with the date.
10. **Point every reader at it.** The project's `README.md` says the kb is the place to start ([template](../0-start/templates/PROJECT_README.md)); the first lines of `AGENTS.md` say read `kb/KB_INDEX.md`, then `kb/FOCUS.md`; and the prompts name both. A codebase or a folder that lives outside this repository gets a row in the hub's domain table, with where it is.

**A map drafted from the folders alone, with no questions asked, is a blueprint, not a map.** It's a fair first draft on a project that's already running. It goes to the owner at step 6 like any other.

## The rules

- **One home.** A file or a fact lives in one place: with the team that changes it. Everything else links to it by ID or path and never keeps a copy. This is the default; the owner confirms it or replaces it at the blueprint step.
- **The tie-breaker** when two teams could both claim something: who has to change it when the fact changes? That team owns it.
- **"Also used by."** Each map row names the domains that depend on it, so the owner of the row knows who to tell.
- **A domain's label is a whole word.** `CONVERSATIONS`, not `CONV`. An abbreviation saves a few characters and can stand for two things, and neither a person nor an agent can tell which without looking it up. A label is read far more often than it is typed.
- **An ID is never reused.** A retired node keeps its row, marked retired, with where its content went.
- **The kb says what is true now.** How it came to be true is in the rounds, the lessons and git.
- **Shared facts go in the kb, not in an agent's memory.** An agent tool's memory may be loaded by other teams' sessions, and by other projects'. Each note says which project and which team it is for, and a session ignores notes addressed to another team. Facts about the product never live only there.
- **The project's rules live in the project's own folder.** Don't rely on a file in a parent folder being loaded.

## Keep it

**Upkeep is part of the project's work, and it is estimated like any other part.** It comes round periodically and is small beside the project, like rebuilding an index. It has rows in the ledger. A project that skips it pays later, in work that drifts.

| When | Who | What |
|---|---|---|
| Every round | Each team | Replace its part of the focus page. History doesn't accumulate there |
| The round a file or folder is created, moved or retired | The team that did it | Its map row, in the same commit |
| The round the owner decides something lasting | The team that was told | A row in the decisions page |
| Every round, before the report | Each team | Run the check; fix or report what it finds |
| When things can't be found in a folder | Its owner | A `README.md` index in the folder; the map points to it |
| When a second team needs a fact | The team that knows it | Written into the kb and linked |
| When the work gets less focused after a long stretch of change: more corrections, more effort for the same result | The owner, or a team that notices | A kb update before anything else: every map against the disk, every domain's rules against the decisions, and the hub's domain table against what the project has become |
| At each kb update | The team that keeps the page | Rules that repeat another, or no longer apply, are removed. A line in the file every session reads stays only if the agent would act differently without it; otherwise it moves to its domain's rules |
| When a folder moves | Whoever moves it | Search every paper and script for its old path first, including paths written as code and not as links |

## Check it

```bash
python3 ../ai-delivery-framework/8-checks/check_project.py .
```

The knowledge-base checks report:

- **GONE:** a path a map names that isn't on disk.
- **UNMAPPED:** a file or folder at the top of a mapped folder that no row covers.
- **STALE:** a focus page older than the newest round of questions.

And by reading:

- Could a new session say what matters this week after reading only the hub and the focus page?
- Does the focus page separate what **holds a goal** from what merely waits? A list of thirty open questions with no such split is noise.
- Is any fact written in two places?
- Could an agent starting work in one domain find that domain's rules from the hub in two steps, without reading another domain's?
- Is there a rule in the file every session reads that applies to one domain only? It belongs with that domain.
- Did the owner approve the domains, the IDs and the split of each dense domain before the maps were filled? Their yes is a row in the decisions page.
- Is there a row that was a guess between two places? It should have been a question.

## Templates

The files this part asks you to copy are in [`templates/`](templates/). Each holds its shape and nothing else.

- [`FOCUS.md`](templates/FOCUS.md): the focus page
- [`KB_INDEX.md`](templates/KB_INDEX.md): the knowledge base's index
- [`MAP.md`](templates/MAP.md): a map of one domain

Where each goes in your project, and when: [the list of every template](../kb/maps/TEMPLATES.md).

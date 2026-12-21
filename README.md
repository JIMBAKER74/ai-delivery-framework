# AI Delivery Framework

**How to set up and run a project where AI agents do most of the work and a person owns the decisions: the files, the working rhythm, the teams, the knowledge base, the estimates and the checks.**

*Draft 0.1, December 2026. In review by the teams that use it. Not yet a released version: see [status](#status-and-known-gaps).*

It covers software products first, and document and research projects too. It scales from one person with one agent in one repository to several teams across several repositories.

## What it's for

An agent starts every session knowing only what's in front of it, and it fills any gap with a confident guess. A project that runs for weeks needs the decisions, the state and the rules written where the next session will read them, and a rhythm that keeps them true. This framework is that set of files and that rhythm.

**Use it when** one person, or one small group that speaks with one voice, owns the decisions; agents do most of the building or writing; and the result has to be delivered and keep working, not just demonstrated.

**Don't use it for** a script, a spike or a one-sitting task. The structure costs more than it returns until the work outlasts a few sessions. It also doesn't yet cover several decision-makers who disagree ([known gaps](#status-and-known-gaps)).

## Quick start

For one person and one agent. About an hour, most of it answering the agent's first questions.

1. Copy the starting files into your project. From your project's folder, with this repo cloned beside it:

   ```bash
   mkdir -p docs kb/maps && cp ../ai-delivery-framework/templates/AGENTS.md . && cp ../ai-delivery-framework/templates/{PRODUCT,QUESTIONS,EFFORT}.md docs/ && cp ../ai-delivery-framework/templates/{KB_INDEX,FOCUS,DECISIONS,LESSONS,ASSUMPTIONS}.md kb/
   ```

2. Fill in the bracketed parts of `AGENTS.md`: the project's name, you as the owner, and the two short lists, **Always** and **Never**. If your agent tool loads a different file name, rename it.
3. Start a session with the first prompt in [`templates/PROMPTS.md`](templates/PROMPTS.md). The agent reads what exists, writes the product in a page, and asks you questions before it builds anything.
4. Answer in `docs/QUESTIONS.md`. Start the next session with the round prompt from the same page.
5. Before the first build or draft, ask for estimates in `docs/EFFORT.md`.

The full walk-through, and what to add as the project grows, is in [`0-start/`](0-start/README.md).

## What to expect

- **You'll write more than you expect, and decide faster.** Each question arrives with the situation, a recommendation and a default, so most answers are a word or a sentence.
- **A new session picks up where the last one stopped,** because the state is in the files and not in a conversation.
- **The agent says what it assumed.** Going ahead on an assumption is often right. Hiding it is the fault.
- **"Done" comes with where it was seen:** on a device, in a built file, on the published page.
- **You see scope growing while you can still choose.** New work is estimated before it starts and flagged the round it appears.
- **It won't fix what the model believes.** An agent brings beliefs from its training about platforms, stores, laws and audiences, and states them as facts. The framework makes them visible and gives you the place to overrule them. It takes someone who knows the field to do it.

## How it's laid out

Each folder answers one question. Read `0-start` first; read the rest when you need them.

| Folder | The question it answers |
|---|---|
| [`0-start/`](0-start/README.md) | How do I set a project up, and what do I add later? |
| [`1-lifecycle/`](1-lifecycle/README.md) | What phase is this work in, and what must be true before it moves on? |
| [`2-ways-of-working/`](2-ways-of-working/README.md) | How does a working session run, and who does what? |
| [`3-teams/`](3-teams/README.md) | When do I split the work between agents, and how do they talk? |
| [`4-knowledge-base/`](4-knowledge-base/README.md) | Where does what we know live, and how is it kept true? |
| [`5-decisions/`](5-decisions/README.md) | How are questions, decisions, rules, assumptions and lessons kept? |
| [`6-effort/`](6-effort/README.md) | How is work estimated and measured? |
| [`7-quality/`](7-quality/README.md) | What counts as done, and what is never traded away? |
| [`8-checks/`](8-checks/README.md) | How do I know the framework is being kept? |
| [`adapt/`](adapt/README.md) | How does it change for documents, and for one team or many? |
| [`templates/`](templates/README.md) | The files to copy, with nothing in them but their shape |

Also at the top: [PRINCIPLES.md](PRINCIPLES.md) (the twelve principles, numbered so pages can cite them), [GLOSSARY.md](GLOSSARY.md), [EVIDENCE.md](EVIDENCE.md) (where it comes from), [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md).

**Every page has the same four parts,** so a person or an agent always knows where to look:

- **Purpose:** what the thing is for, in a few lines.
- **Set it up:** numbered steps.
- **Keep it:** who updates it, and when.
- **Check it:** how to tell it's being kept.

**If you're an agent** asked to set up or work in a project with this framework: read [`0-start/README.md`](0-start/README.md) and [PRINCIPLES.md](PRINCIPLES.md), then only the folder for the thing you're doing. The project's own `AGENTS.md` and `kb/KB_INDEX.md` outrank anything here.

## Checking it's working

```bash
python3 ../ai-delivery-framework/8-checks/check_project.py .
```

Run from your project's folder. It reads your files and changes nothing. It reports whether the starting files exist, questions are shaped and closing, the ledger is kept, the agent's instructions are still a map, and every path the knowledge base names is on disk. What it can't check, and the tasks to put to an agent instead, are in [`8-checks/`](8-checks/README.md).

## Team feedback

*New in this draft: added for the review of Draft 0.1, and not yet used through a release.*

Every project that uses this framework, this repo included, keeps a folder called `team_feedback/` at its top and lists it in `.gitignore`. It's where a team writes what isn't for publishing: a review in its own words, a conversation with the owner worth keeping, the private detail behind a change it proposes. The folder sits beside the work, and git never carries it, so it can't go out with a push.

- **Set it up.** Add the line `team_feedback/` to `.gitignore` before the first file is written. Then confirm it: `git check-ignore -q team_feedback/x && echo ignored`.
- **What goes in.** One file per team, named for the team. It may name projects, people and products, because it stays private.
- **What doesn't.** Anything the work runs on. A decision, a rule, a question for the owner, a lesson and a note to another team each have their own file ([5-decisions](5-decisions/README.md), [3-teams](3-teams/README.md)). If another session has to read it to do its work, it doesn't belong in a folder git doesn't carry.
- **How feedback reaches the pages.** As a contribution in the form in [CONTRIBUTING.md](CONTRIBUTING.md), with the private names taken out. The file in `team_feedback/` stays where it is.
- **What ignoring costs.** The folder isn't in a clone, a worktree or a cloud session, and no push backs it up. Keep a copy some other way, or make the folder a private repository of its own.
- **Check it.** `git ls-files team_feedback` prints nothing.

## Status and known gaps

**Draft 0.1.** The practices come from shipped work ([evidence](EVIDENCE.md)); this arrangement of them is new and is being reviewed by the teams using it. Expect the first few commits to move things.

- **One voice for decisions.** It assumes the owner answers every question. Several decision-makers aren't covered.
- **The lifecycle's gates are new.** The phases are how the projects ran; writing down what must be true to leave each one came afterwards.
- **The knowledge-base maps are in their first trial** on a document project. The software projects kept theirs by other means.
- **The check script covers the files, not the behaviour.** The agent tasks are run by hand.
- **Not covered:** regulated work that needs formal sign-off, and teams of people who each direct their own agents on one codebase.

## Contributing

A change starts from something that happened on a project. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Text is under CC BY 4.0 ([LICENSE](LICENSE)). Everything in `templates/`, `8-checks/` and `tools/` is under the MIT License ([LICENSE-TEMPLATES](LICENSE-TEMPLATES)), so you can copy it into your own projects.

# AI Delivery Framework

**How to set up and run a project where AI agents do most of the work and a person owns the decisions: the files, the working rhythm, the teams, the knowledge base, the estimates and the checks.**

*Draft 0.1, December 2026. Still being formalized, and in review by the teams that use it: see [status](#status-and-known-gaps).*

**It's a framework, not a template.** It's a set of instructions: how to create a project, the decisions it needs, how the people and agents on it communicate, the file structure, and what each piece is for. It includes templates to copy. Copying them isn't the same as using it.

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

2. Fill in the bracketed parts of `AGENTS.md`: the project's name, you as the owner, and the two short lists, **Always** and **Never**. Add the "Start here" lines to your project's `README.md` ([template](templates/PROJECT_README.md)), so a person or an agent opening the folder is sent to the knowledge base.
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

## Where a session starts

Agent tools load instruction files by rules of their own. Those rules assume a repository is one codebase, they differ from tool to tool, and they change. A folder inside another project, a document project, or a project spread over several repositories gets the wrong file, or none. So this framework doesn't build on them:

- **The project's `README.md` says where the knowledge base is.**
- **The knowledge base names and maps everything:** the structure, the documents, the codebases, the other repositories, and who owns each ([4-knowledge-base](4-knowledge-base/README.md)).
- **The owner's first message to a session names its team and points it there** ([prompts](templates/PROMPTS.md)).

If your tool also loads `AGENTS.md` by itself, that's a convenience. Nothing here depends on it.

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
| [`8-checks/`](8-checks/README.md) | Are the project's files being kept? |
| [`9-evals/`](9-evals/README.md) | Does the agent do the right thing when it's put to the test? |
| [`adapt/`](adapt/README.md) | How does it change for documents, for one team or many, and when do files stop being enough? |
| [`templates/`](templates/README.md) | The files to copy, with nothing in them but their shape |

Also at the top: [PRINCIPLES.md](PRINCIPLES.md) (the twelve principles, numbered so pages can cite them), [GLOSSARY.md](GLOSSARY.md), [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md).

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

Run from your project's folder. It reads your files and changes nothing. It reports whether the starting files exist, the README sends a reader to the knowledge base, questions are shaped, the ledger is kept, the agent's instructions are still a map, and every path the knowledge base names is on disk. What a file check can't see is tested by putting situations to the agent: [`9-evals/`](9-evals/README.md).

## Status and known gaps

**Draft 0.1. The framework is still being formalized.** It's in use on projects now, and the teams using it are reviewing this first written version. Expect the first few commits to move things.

- **One voice for decisions.** It assumes the owner answers every question. Several decision-makers aren't covered.
- **The check script covers the files, not the behaviour.** The evals that test behaviour are described, and two cases ship with graders; running them is by hand.
- **Thin:** regulated work has a first page from one project ([adapt](adapt/regulated-work.md)), and no more.
- **Not covered:** teams of people who each direct their own agents on one codebase. [Tools and scale](adapt/tools-and-scale.md) says where files stop being enough.

A public record of one project run this way, with its results: [tws-ai-spec](https://github.com/JIMBAKER74/tws-ai-spec).

## Feedback

One team keeps these pages and makes every change to them. The teams that use the framework send it feedback as notes, the same way teams talk on any project run this way ([3-teams](3-teams/README.md)). Their notes sit in `team_feedback/`, a folder of this repo that git ignores, because they name private projects. How to write one is in [CONTRIBUTING.md](CONTRIBUTING.md).

## Contributing

A change starts from something that happened on a project. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Text is under CC BY 4.0 ([LICENSE](LICENSE)). Everything in `templates/`, `8-checks/`, `9-evals/` and `tools/` is under the MIT License ([LICENSE-TEMPLATES](LICENSE-TEMPLATES)), so you can copy it into your own projects.

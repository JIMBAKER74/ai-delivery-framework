# AI Delivery Framework

**How to set up and run a project where AI agents do most of the work, people decide what the product is, and everyone with a say can see the work and be heard.**

*Version 1.1.0, December 2026. Written from products that shipped: see [where it comes from](#where-it-comes-from).*

**It's a framework, not a template.** It's a set of instructions: how to create a project, the decisions it needs, how the people and agents on it communicate, the file structure, and what each piece is for. It includes templates to copy. Copying them isn't the same as using it.

It covers software products first, and document and research projects too. It scales from one person with one agent in one repository to several teams across several repositories.

## What it puts first

Most ways of working with AI agents are made by engineers for engineers. The person's part is to approve a specification, a plan or a change to the code ([research](research/other-approaches.md)). That fits when the one who knows what the product must be is also the one reading the code. Often they aren't the same person.

This framework starts from the other end:

1. **Stakeholders have a view and a voice.** The people a product is for, and the people who have to live with it, can follow the work while it can still change, and what they say reaches it in their own words ([stakeholders](stakeholders/README.md)).
2. **People decide the product, in writing.** Every question is answered by a person, and we know who. One person, the product's owner, is responsible for it and signs off its requirements. An agent's account of a decision is kept apart from the person's own words ([5-decisions](5-decisions/README.md#who-answers-and-who-signs-off)).
3. **The agent asks, and says what it assumed.** It doesn't fill a gap with a confident guess and build on it.
4. **The engineering method is left to your agent tool and your team,** on purpose. The gains we see are in getting the product right, not in how the code is written.

**What it costs.** Answering an agent's questions is work, and it is a person's: the owner's, or whoever the owner has asked to answer. So is the first day: reading these pages, writing the ground rules, and carrying a page out to anyone who doesn't work in the project's files, and their answer back. This framework keeps that work small where it can and counts it where it can't. It doesn't make it go away, and we don't think it should be handed to another agent. What is being done about it is in [what is being worked on](ROADMAP.md). That includes a toolset, so that several people can answer and review without reading and writing plain files, and so that each person's responses are tracked and organised.

## Where it comes from

**The products came first, and the framework was written from them.**

- **The first project** took two apps, a server and a website from the first commit to submission in Apple's, Google's and Amazon's stores in 46 days, with AI agents writing nearly all of the code. All six store listings are live. It shipped more than its first plan said was possible. Its owner, who has estimated mobile work for companies large and small, puts the same work without agents at a team of about ten engineers taking about twice as long.
- **A second product,** built the same way, has shipped since. Using the framework a second time showed where it was thin, and that is what version 1 mends.
- **Other projects are in flight,** and they support the expectation that it carries.

**What "it works" means here** is four things, and none of them is a matter of taste: the product was built to its requirements, it reached production, the people it was for approved it, and it took less than the estimate of the alternative. The first project by those four, and what your own team can show: [what it has delivered](research/results.md). Its public record: [tws-ai-spec](https://github.com/JIMBAKER74/tws-ai-spec).

## What it's for

An agent starts every session knowing only what's in front of it, and it fills any gap with a confident guess. A project that runs for weeks needs the decisions, the state and the rules written where the next session will read them, and a rhythm that keeps them true. This framework is that set of files and that rhythm.

**Use it when** each product has one person responsible for it, who signs off its requirements; agents do most of the building or writing; and the result has to be delivered and keep working, not just demonstrated. Others can answer questions and review beside that person, each by name.

**Don't use it for** a script, a spike or a one-sitting task. The structure costs more than it returns until the work outlasts a few sessions.

## Quick start

For one person and one agent. About an hour, most of it answering the agent's first questions.

**Evaluate first.** "Adopt the framework" is a request to evaluate before anything is copied ([evaluate before adopting](0-start/preparing.md)). On a new, empty project that is a few lines and your yes, and the steps below follow. On a project that already exists it is an evaluation in a folder of its own that changes nothing until you answer, and the answer may be yes, part, later or no.

1. Copy the starting files into your project, or ask your agent to. Each template sits with the part that explains it, in that part's `templates/` folder. From your project's folder, with this repo cloned beside it:

   ```bash
   # F is where the framework is: beside the project, as here, or a submodule inside it (F=ai-delivery-framework).
   # cp -n never overwrites: a running project keeps its own AGENTS.md and fills it from what exists (0-start).
   F=../ai-delivery-framework; mkdir -p docs kb/maps; cp -n $F/0-start/templates/AGENTS.md .; cp -n $F/1-lifecycle/templates/PRODUCT.md $F/5-decisions/templates/QUESTIONS.md $F/6-effort/templates/EFFORT.md docs/; cp -n $F/4-knowledge-base/templates/{KB_INDEX,FOCUS}.md $F/5-decisions/templates/{DECISIONS,LESSONS,ASSUMPTIONS}.md kb/
   ```

2. Fill in the bracketed parts of `AGENTS.md`: the project's name, you as the owner, and the two short lists, **Always** and **Never**. Add the "Start here" lines to your project's `README.md` ([template](0-start/templates/PROJECT_README.md)), so a person or an agent opening the folder is sent to the knowledge base.
3. Start a session with the first prompt in [the prompts page](2-ways-of-working/templates/PROMPTS.md). The agent reads what exists, writes the product in a page, and asks you questions before it builds anything.
4. Answer in `docs/QUESTIONS.md`. Start the next session with the round prompt from the same page.
5. Before the build, ask for estimates in `docs/EFFORT.md`. A prototype may come first.

The full walk-through, and what to add as the project grows, is in [`0-start/`](0-start/README.md).

## What to expect

- **You'll write more than you expect, and decide faster.** Each question arrives with the situation, a recommendation and a default, so most answers are a word or a sentence. On a busy round it is still an hour of your attention ([what is being worked on](ROADMAP.md)).
- **A new session picks up where the last one stopped,** because the state is in the files and not in a conversation.
- **The agent says what it assumed.** Going ahead on an assumption is often right. Hiding it is the fault.
- **"Done" comes with where it was seen:** on a device, in a built file, on the published page.
- **You see scope growing while you can still choose.** New work is estimated before it starts and flagged the round it appears.
- **It won't fix what the model believes.** An agent brings beliefs from its training about platforms, stores, laws and audiences, and states them as facts. The framework makes them visible and gives you the place to overrule them. It takes someone who knows the field to do it.

## Where a session starts

Agent tools load instruction files by rules of their own. Those rules assume a repository is one codebase, they differ from tool to tool, and they change. A folder inside another project, a document project, or a project spread over several repositories gets the wrong file, or none. So this framework doesn't build on them:

- **The project's `README.md` says where the knowledge base is.**
- **The knowledge base names and maps everything:** the structure, the documents, the codebases, the other repositories, and who owns each ([4-knowledge-base](4-knowledge-base/README.md)).
- **The owner's first message to a session names its team and points it there** ([prompts](2-ways-of-working/templates/PROMPTS.md)).
- **If your tool keeps a memory of its own between sessions, treat it as a cache.** Anything a session on another machine would need is in the project's files, and the memory holds a pointer to it.
- **If your tool loads a file of its own name and not `AGENTS.md`,** give it that file with one line in it: read `AGENTS.md`. One set of instructions, two ways in.

If your tool also loads `AGENTS.md` by itself, that's a convenience. Nothing here depends on it.

## How it's laid out

Each folder answers one question. Read `0-start` first; read the rest when you need them.

**It is a set of reference pages, not something read once.** Its own knowledge base, [`kb/`](kb/KB_INDEX.md), finds the page you need by subject, by who you are, by the question you have, or by how your project is shaped. It also holds the list a running project is read against, at a gate or as it grows, to see that the rules are still being followed ([8-checks](8-checks/README.md#checking-the-project-against-the-framework)).

| Folder | The question it answers |
|---|---|
| [`0-start/`](0-start/README.md) | How do I set a project up, and what do I add later? |
| [`stakeholders/`](stakeholders/README.md) | Who else has a say, and how do they see the work and speak into it? |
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
| [`research/`](research/README.md) | What has it delivered, how do others approach this, and how has it been tested? |
| [`kb/`](kb/KB_INDEX.md) | Where is the page for my subject, my role, my question or my kind of project? |

Also at the top: [PRINCIPLES.md](PRINCIPLES.md) (the twelve principles, numbered so pages can cite them), [GLOSSARY.md](GLOSSARY.md), [ROADMAP.md](ROADMAP.md) (what is being worked on), [UPGRADING.md](UPGRADING.md) (moving a project to a newer version), [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md).

**Every page of instructions has the same four parts,** so a person or an agent always knows where to look:

- **Purpose:** what the thing is for, in a few lines.
- **Set it up:** numbered steps.
- **Keep it:** who updates it, and when.
- **Check it:** how to tell it's being kept.

A part that has files to copy ends with a fifth, **Templates**, and keeps them beside it in its own `templates/` folder.

**If you're an agent** asked to set up or work in a project with this framework: read [`0-start/README.md`](0-start/README.md) and [PRINCIPLES.md](PRINCIPLES.md), then only the folder for the thing you're doing. [`kb/KB_INDEX.md`](kb/KB_INDEX.md) finds it. The project's own `AGENTS.md` and `kb/KB_INDEX.md` outrank anything here.

## Checking it's working

```bash
python3 ../ai-delivery-framework/8-checks/check_project.py .
```

Run from your project's folder. It reads your files and changes nothing. It reports whether the starting files exist, the README sends a reader to the knowledge base, questions are shaped, the ledger is kept, the agent's instructions are still a map, every path the knowledge base's maps name is on disk, which rules name nothing that checks them, and how much the newest round asks the owner to read. What a file check can't see is tested by putting situations to the agent: [`9-evals/`](9-evals/README.md).

## Status and known gaps

**Version 1.1.0.** We have had early success with this framework on two shipped products, and those shaped this version. Other projects are in flight that support the expectation that it will benefit them as well. Teams on those projects reviewed the draft, and their notes changed it. What it has delivered: [research/results.md](research/results.md). How it has been tested: [research/tests.md](research/tests.md).

**What it doesn't cover yet:**

- **Several people answering is kept by hand.** Any named person with a say can answer a question, and the owner signs off the requirements ([who answers](5-decisions/README.md#who-answers-and-who-signs-off)). In plain files that is a name on each answer. On the first projects one person answered the questions. We are working on tools that track and organise different stakeholders' responses, so that requirements are collected more completely and a bad assumption or a misreading is caught sooner.
- **Answering costs a person time.** See [what it costs](#what-it-puts-first).
- **Eval runs from outside.** Five cases ship with graders, and twelve runs are recorded, all passes ([results](9-evals/RESULTS.md)). They were made from the session that keeps the framework. Runs in a clean session, and by other people, are next.
- **Stakeholders take part through plain files.** Who has a say, how each sees the work and how their words reach it are written from how the first projects worked with a planning partner, testers and outside reviewers ([stakeholders](stakeholders/README.md)). With plain files someone carries each page out and each answer back. Making that light for a larger group is what the toolset is for.
- **It installs nothing.** It is instructions, templates, and scripts that only read: a project check, a public check, a check of this repository's own kb, and a grader for each eval case. A toolset is being designed ([what is being worked on](ROADMAP.md)).
- **Regulated work** has a first page, from one project ([adapt](adapt/regulated-work.md)).
- **Several people each directing their own agents on one codebase** follow the same rules as any teams: one owner for each folder, notes, and contracts ([3-teams](3-teams/README.md)). We haven't yet run a project that way with more than one person directing. [Tools and scale](adapt/tools-and-scale.md) says where files stop being enough.

The public record of the first project, with what was measured kept apart from what was estimated: [tws-ai-spec](https://github.com/JIMBAKER74/tws-ai-spec).

## Feedback

One team keeps these pages and makes every change to them. The teams that use the framework send it feedback as notes, the same way teams talk on any project run this way ([3-teams](3-teams/README.md)). Their notes sit in `team_feedback/`, a folder of this repo that git ignores, because they name private projects. How to write one is in [CONTRIBUTING.md](CONTRIBUTING.md).

## Contributing

A change starts from something that happened on a project. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Text is under CC BY 4.0 ([LICENSE](LICENSE)). Every folder named `templates/`, and everything in `8-checks/`, `9-evals/` and `tools/`, is under the MIT License ([LICENSE-TEMPLATES](LICENSE-TEMPLATES)), so you can copy it into your own projects.

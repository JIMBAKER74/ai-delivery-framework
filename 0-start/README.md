# Start a project

## Purpose

Get a project to the point where an agent can work in it across many sessions without you repeating yourself: nine small files and the project's README, a first round of questions answered, and estimates before the build.

## Set it up

**What you need:** a folder for the project (a git repository is best: it gives you history for free), an AI agent that can read and write files in it, and an hour.

**One project, one top folder.** Don't start a project inside another project's repository. Rules that a parent folder supplies stop applying the day the project moves, and nothing tells you.

### Day one

1. **Copy the starting files** (the command is in the [README](../README.md#quick-start)). Each template sits with the part that explains it, in that part's `templates/` folder; [the list of all of them](../kb/maps/TEMPLATES.md) says where each goes and when.

   ```text
   your-project/
     AGENTS.md            the agent's instructions: a map, and the rules that never bend
     docs/
       PRODUCT.md         the product in a page
       QUESTIONS.md       the agent asks, you answer
       EFFORT.md          estimates before, actuals after
     kb/
       KB_INDEX.md        start here: what is true now, and where things are
       FOCUS.md           what matters now, and what waits on you
       DECISIONS.md       what you decided, in your words
       LESSONS.md         mistakes worth remembering
       ASSUMPTIONS.md     what the agent assumed when it filled a gap
       maps/              where things are, once there's enough to map
   ```

   Those are the nine you copy. The first session writes a tenth, `docs/DISCOVERY.md`: what there was to read, what is known and where each thing came from, the list of where to look for what's missing with each line marked, and what wasn't done. It has no template. It is written once and kept as the record of the starting point.

   Then give the project's `README.md` its "Start here" lines ([template](templates/PROJECT_README.md)): what the project is, that the knowledge base is in `kb/`, and which file to read first. A person or an agent who opens the folder knowing nothing reads the README, and the README sends them to the kb.

   `docs/` holds the papers you and the agent work in. `kb/` holds what is true now. For a document project the folder itself is the papers, and these files can sit at its top ([adapt](../adapt/software-and-documents.md)).

2. **Write the ground rules in `AGENTS.md` yourself, before the agent reads anything else:** two lists, Always and Never. They are agreements more than orders: what you and the agents hold to, and they bind both. They're the only part the agent must not draft, and requirements written before them can already have ruled an item out. They grow: most ground rules come out of later answers, and you review the list when one is added.
   - **Always:** what the product must always have. For an app that has to earn: usage analytics, crash reports that reach you, and income. For a website: usage analytics, seen arriving; one answer for each fact, the same on every page; and the addresses and files others depend on keep answering. For an internal tool: usage analytics and error reports that reach you. For a document project: nothing published without your yes, and your facts taken from a verified record.
   - **Never:** secrets in tracked files or printed into a report, anything sent or published without your yes, changes to what another team owns. The template adds a starting set of what always comes to you first: what can't be undone, money, an agreement made in your name, anything outside the project's folders. Keep, change or strike each.
   - **How you want reports:** technical, or plain: what happened, what it changes, and what you have to do ([ways of working](../2-ways-of-working/README.md)).

3. **Run the first session** with the first prompt in [the prompts page](../2-ways-of-working/templates/PROMPTS.md). The agent:
   - reads everything that exists (old code, notes, research) and writes what it found;
   - writes the product in a page, with a **not-yet** list, so a gap is never mistaken for a decision;
   - asks its questions in `docs/QUESTIONS.md` and builds nothing yet.

   If the project copies another one, every rule and mechanic carried over is an assumption until you confirm it for this product. The agent writes each one in `kb/ASSUMPTIONS.md`.

4. **Answer in the file.** Then start the next session with the round prompt, which says you've answered and repeats the answer that matters most.

5. **Ask for estimates before the build.** A prototype may come first: the cheapest version that shows the idea, with one row in the ledger for it ([1-lifecycle](../1-lifecycle/README.md)). Before the build itself, paste the third prompt, "Before the build". The agent splits the work by product and by feature, gives each piece points, and marks it required or under consideration ([6-effort](../6-effort/README.md)).

6. **Confirm a new session finds its way in from the files, not from the tool.** Agent tools load instruction files by their own rules, which assume one repository is one codebase and which differ and change; a project inside another folder can get a parent's rules, or none. Don't build on that. Open a fresh session, give it only the first two sentences of the first prompt (which files to read), and ask what this project must always have and where its documents and code are. It should answer from `AGENTS.md` and the kb. If it can't, fix the README's "Start here" lines and the kb index, not the tool's settings. Run the test with the tool's own memory off, or on a machine that has none: a test that passes because the tool remembered is not a pass. If the tool loads a file of its own name and never `AGENTS.md`, give it that file with one line pointing to `AGENTS.md`. And **if a test in the repository reads an instruction file, the test wins**: put the framework's map in the other file and point to the one the tests read.

7. **Before the first push anywhere,** check whether the repository is public or private, and run the public check if it's public ([8-checks](../8-checks/README.md)).

### What holds until the owner has chosen

A first session meets a dozen things that are the owner's to choose and that nobody has chosen yet. It doesn't stop for them and it doesn't choose for the owner. These hold meanwhile, and the ones that matter are asked:

- **The Always list stays unwritten.** No agent drafts it. The template's bracketed lines stay as they are, so the check reports the list as empty, which is true. The session's first question asks for it, and nothing is designed or built until it is answered. The examples on this page may be shown to the owner, as examples.
- **The Never list's starting lines hold as written** until the owner changes or strikes them.
- **Reports are plain.**
- **The scale for points is the example in [6-effort](../6-effort/README.md).** The first session's own work gets no row: estimates begin before the build.
- **The words for a feature's state are the template's five.**
- **The first session is Round 1.**
- **No domain is named in the hub** until the owner has approved the blueprint ([4-knowledge-base](../4-knowledge-base/README.md)). Until there are maps, the table in the project's README says where things are.
- **Where a template asks for a team and there is one agent,** write "the project".
- **Where a template asks for the owner's words and there are none,** write "none yet", put what you were told beside it marked as not the owner's, and ask the owner to confirm it.
- **Whoever starts a session and isn't the owner** is a person with a say, and is treated as the product page names them. If it gives them kinds of question to answer, their answers there stand, by name. If it doesn't name them yet, what they say is kept word for word as theirs, and the decisions wait for the owner.
- **If the folder isn't a git repository,** the session says so and asks. It makes no remote and pushes nothing.
- **The project check runs before the first report,** like any other.

### Adopting it on a project that's already running

**Evaluate first** ([evaluate before adopting](preparing.md)): an evaluation, in a folder of its own, that changes nothing in the project until the owner answers. The answer may be yes, part, later or no. The steps below come after that gate. Don't run the quick start's copy command on such a project before then, even when the owner's words were "adopt it".

**Adoption doesn't require restructuring.** A project keeps its own file and folder names wherever they do the job a framework file does; the kb's index says which file does which job, and the check is told where they are. What a project may need is a **product folder**: a codebase on its own has nowhere for the papers that people other than its engineers need, so it gets a folder above it, or a few folders inside it.

The same files, filled from what exists instead of from nothing. Allow a full round.

1. **The agent gathers the owner's standing rules** from wherever they are now (old instructions, answers, notes) into the Always and Never lists, each with where the owner said it. **The owner confirms or replaces them.** The agent gathers; it doesn't invent.
   - **If someone else started the project, or what it must do isn't written down** in the owner's words, recover the requirements before the build goes on: [taking over a project](../adapt/taking-over-a-project.md). If the work is inside a company, read [inside a company](../adapt/inside-a-company.md) too.
2. **Keep the questions file you have.** Don't renumber it. From the next round on, new questions take the shape in the template, under a `Round N` heading. Tell the check which round that is and what your numbers start with (`--since-round`, `--question-prefix`), so it reads the new ones and leaves the old ones alone. A prefix may end in a hyphen: `--question-prefix PQ-` reads `PQ-12`. Sections headed by a date and not a round are read as "round not known", and are counted and not checked.
3. **Write the focus page first,** before any map. It's the page that pays back soonest: the goals in the owner's words, and which open questions hold one.
4. **Map what exists** ([4-knowledge-base](../4-knowledge-base/README.md)): ask the owner what they come to it for, measure the domains, then one row per thing someone would look for. Move nothing yet. A map of where things are comes before any tidying. **Files you already keep can stay where they are:** decisions or lessons kept in `docs/` don't have to move into `kb/`. The check finds them in either, and the kb's index says where each is.
5. **Start the ledger from today.** Don't estimate work that's already done. Say in its header when it started.
6. **Run the check** and treat the first run's failures as the to-do list. If it says it could not read a file that isn't empty, fix how it's run before anything else: a check that reads a kept project as empty gets switched off.

### What to add, and when

Add a piece when the failure it prevents shows up. Not before.

| When this happens | Add this | Page |
|---|---|---|
| An answer settles how the product behaves | A numbered rule that quotes you, in `kb/rules/` | [5-decisions](../5-decisions/README.md) |
| The project meets its first key, token or password | A page of credentials by name, never the value, read before any command is run | [template](templates/CREDENTIALS.md) |
| Keeping the record by hand costs more than it gives, or a second machine or person joins | Scripts first, then a tool | [adapt: tools and scale](../adapt/tools-and-scale.md) |
| You can't find things in a folder | A map in `kb/maps/`, and an index in the folder | [4-knowledge-base](../4-knowledge-base/README.md) |
| A second agent builds another part | A team for each part, and a contract between them | [3-teams](../3-teams/README.md) |
| Someone besides you has a say in the product, answers questions about it, or has to live with it | A line for each in the product page, with what is theirs to answer, and a review page for what they look at | [stakeholders](../stakeholders/README.md) |
| A release or a publication is coming | A checklist in the order it can be done | [7-quality](../7-quality/README.md) |
| An answer has become a rule | Something that checks it besides the builder's word, named in the rule, and when it runs | [9-evals](../9-evals/README.md) |
| One questions file is holding several products | One questions file per product or team | [3-teams](../3-teams/README.md) |

## Keep it

- **You:** answer in the file; start each round with a prompt that points at your answers; say "make sure we don't do that again" when a mistake is worth a lesson.
- **The agent:** reads the kb index, the focus page and the newest round before it works; keeps every file in the list above current in the round the fact changes.

## Check it

Before each report, the first included, from the project's folder. On day one it fails on the Always list until the owner has written it, which is true and not the agent's to fix:

```bash
python3 ../ai-delivery-framework/8-checks/check_project.py .
```

And by eye:

| Working | Not working | What to do |
|---|---|---|
| You answer most questions in a word or a sentence | Questions arrive as menus, or bundle three decisions | Ask for them again: one matter, a pick, a default |
| A new session carries on without a recap from you | You're re-explaining the project each session | Ask what it read first; fix the kb index and focus page |
| The questions you get are about what you want, and few | You answer for an hour and the product is no nearer | Read the `owner-reading` note from the check, and say when it's too much. Ask for better defaults, and for the agent's own account of what it understood before it builds ([what is being worked on](../ROADMAP.md)) |
| The same misunderstanding doesn't come back | You're restating a rule you already gave | A lesson, and a rule with a check if it can have one |
| Open questions get answered, or are marked obsolete when you review them | Open questions pile up unread | Read them through together: answer, ask again in today's terms, or mark obsolete with the reason. How long is too long is your call, not a fixed number of rounds |
| "Done" says where it was seen | "It works" fails when you try it yourself, with every test passing | Ask where it was seen, as whom, and what that depended on |
| A fresh session can say what the project must always have | It can't, or it recites a different project's rules | It's reading a tool-loaded file from somewhere else. Name this project's files in the first prompt: see step 6 |

## Templates

The files this part asks you to copy are in [`templates/`](templates/). Each holds its shape and nothing else.

- [`AGENTS.md`](templates/AGENTS.md): the agent's instructions and the ground rules
- [`CREDENTIALS.md`](templates/CREDENTIALS.md): how keys and tokens are handled
- [`PROJECT_README.md`](templates/PROJECT_README.md): the "Start here" lines for the project's README

Where each goes in your project, and when: [the list of every template](../kb/maps/TEMPLATES.md).

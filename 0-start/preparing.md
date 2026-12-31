# Evaluate before adopting

*Written from preparing a complex internal project and its sister project for adoption. Then tried looking back, on a hub of five teams that had adopted without it, and on the framework's own working project. Three uses. Expect it to change.*

## Purpose

**"Adopt the framework" is a request to evaluate first.** Nobody should assume that adopting is a good thing for their project, and an agent told to adopt doesn't start by copying files. It starts by finding out what is there, what the framework would change, what that would cost, and where it would and wouldn't help. It writes that down in a folder of its own and **changes nothing else**. The owner reads it and answers. The answer may be yes, part of it, later, or no.

This holds for every project. What differs is how much there is to evaluate:

- **A new, empty project.** There is nothing to overwrite, no work in flight and nobody else to ask. The evaluation is a few lines in the agent's first message: what the product is taken to be, who has a say, what the framework will add and what the owner will have to read and answer in the first week. The owner says yes, and the [quick start](../README.md#quick-start) follows.
- **A project that already exists.** It has files the agent's instructions may be in, work in flight, history of uneven worth, other repositories it leans on, requirements nobody wrote down as requirements, and people who aren't named yet. Copying the starting files into it before those are known can overwrite something that mattered, break a test, and build the framework on a guess about what the project is. The ten steps below are for this.
- **A project that adopted already,** without an evaluation or on an older version. The same folder, looking back ([below](#a-project-that-already-adopted)).

The folder the evaluation leaves is the record of the starting point. When something goes wrong later, it is where "what happened?" begins.

**How much.** The ten steps are for a project with history, several repositories, several people with a say, or work inside a company. A project with one repository and one person with a say takes the steps it needs, and its index says which were left out and why. Steps 1, 2, 8 and 10 are never left out: the folder, the work in flight, the reading against the framework, and the owner's answer.

## Set it up

1. **Make the evaluation folder,** beside the project's papers and not inside a codebase's source: `framework_review/`, or a name the owner prefers. Give it an index from the [template](templates/PREPARATION.md), and a questions file in the [template's](../5-decisions/templates/QUESTIONS.md) shape with a number series the project doesn't already use (`FQ` and `FC`, say), so it can't be confused with the project's. **Change nothing else in the project.** The agent goes ahead on each question's default meanwhile, and says so. Nothing in an evaluation is outward or hard to undo, so the defaults can carry the work; the record is what matters.
2. **Take stock of work in flight,** in every repository the adoption will touch. **First, a rule for the looking itself: read no remote's address, configuration file or environment file unmasked.** Listing remotes is how a project prints a live credential on its first day. Write the [credentials page](templates/CREDENTIALS.md) from names only before anything else, and search a page you didn't write for the shape of a key before reading it whole. Then the stock: commits no remote has, uncommitted files, stashes, worktrees, and a second checkout of the same repository. The file check lists most of it (`work-on-one-machine`). Ask the owner to commit and push what should be kept before adoption starts. Adoption itself happens **on a new branch in each affected repository**, never on top of someone's unfinished work.
3. **Map the workspace, not only the repository.** Repositories, submodules and their parents, worktrees, and copies; the branch each treats as the truth; who decides for each. Then **open a session where the work is done and write down what it loaded**: instruction files, including any from a parent folder or a sibling repository, the skills the tool offered, and what each tells an agent to do. Agents read other projects and adopt from them. That isn't wrong, but nobody who owns the work should be surprised by it. What is adopted from elsewhere becomes visible here, and the ways of working are agreed, not inherited by accident. Three things to find while you are there:
   - **Each file's rules on running things,** read before anything is run in that repository: memory, cores, what a build writes to.
   - **Tests that read the repository's papers.** Search the tests for the instruction file's name and for `.md`. Where one exists, it is run before and after any file is added, and it outranks a template.
   - **What the tool's own memory holds that no file does.** A fact or a rule kept only there is on one machine, and the owner can't review it in the project.
4. **Find the products, and how projects relate.** Which folder is the product folder: the one that holds what every person with a say needs, and not only the code. A project that is only a codebase may need a folder above it for the papers, or a few folders inside it; the framework doesn't force either. Then the relationships: a sister project with the same owner; a **parent–child pair**, where one project's tools, or its agents' skills, serve another project's work; a neighbour someone else decides for ([3-teams](../3-teams/README.md)). For each related project, ask: **should the framework be applied to it too, together or in turn?**
5. **Find what the agent can reach.** The connected tools it has, such as an issue tracker, a wiki, a code host, a quality scanner or a shared drive, each through whatever connection the agent tool offers. Also the skills it has, and what each tool lets it read or write. Write them down. In an evaluation they are used **read-only**. Ask the owner for the documents that live elsewhere: a plan, a contract, a spreadsheet, a slide deck. Projects usually have them, and they are given when asked.
6. **Review the documents in bulk.** Skim every folder of papers, and what the tracker and the wiki hold, by dates and context clues. Sort each into: **active** (maintained); **founding** (old, untouched, and still the source of a goal, rule or decision); **partly useful** (useful for a while; name the parts that still hold); **overcome by events (OBE)** (name the event); **record** (logs, evidence: what happened, never what to do). Date the events that overtook things, and read the dates written inside documents: an import or a migration can give a thousand files one commit date. The result is a short reading list for someone starting now, which is what anyone who wants to "just get started" expects the agent to have done.
7. **Discover the requirements.** From the founding and partly useful sources, inside the repository and out (tickets, wiki pages, code and its comments, tests, settings), into a register of candidates, each with its source, kind and currency ([taking over a project](../adapt/taking-over-a-project.md)). From the same sources, collect **candidates for the Always and Never lists**, each with whose words it is. The agent collects; the owner writes the lists.
8. **Read the project against the framework.** Run the file check, with the options the project needs, and go down [what a project has, and when](../kb/maps/WHAT_A_PROJECT_HAS.md) ([8-checks](../8-checks/README.md#checking-the-project-against-the-framework)).
9. **Say what adoption would take, and what it would give.**
   - **The changes, in stages, each in points,** with the owner's part beside each stage, in reading and answers. The agent's points are not the whole cost.
   - **Each stage names the product work it arrives with.** A stage with none waits. Say what the product delivers in the same rounds, so the owner sees both. A project can spend weeks on its papers while nothing that runs changes.
   - **The path:** keep the project's own names and folders where they do the job, or move to the framework's.
   - **Where the framework is expected to help, and where it isn't.** Mark each claim as seen here, read in a file, or the agent's own judgement. A score, if one is given, is the agent's judgement and says so.
   - **Predictions:** a short list of things that will be true if adopting worked, each one something a person can look for later.
10. **Ask, then pass the gate.** The questions go to the owner in the evaluation's questions file. The owner's answer is recorded in their words, and it is one of four:
    - **Yes,** with the path and the stages.
    - **Part of it:** which pieces are taken and which are not. "Keep the six files that pay, add nothing ahead of need" is a good answer.
    - **Later:** what it waits for.
    - **No.** The evaluation folder stays as the record of why.

    With a yes or a part, the record also names **the round in which the predictions are read back**.

**Sometimes useful: a summary someone outside can read.** Inside a company, a manager, a security reviewer or another team may want to see the starting point before agreeing. That is the evaluation's findings with private names replaced by a key, a private list of those names for the [public check](../8-checks/README.md#publishing-safely), and the owner's review before it leaves. Write it only when someone will read it.

## After the gate

- **The predictions are read back** in the round the owner named, one by one: happened, and where it was seen; didn't happen; too early to tell. The result is written in the evaluation folder and, at a release, in [the outcome](../7-quality/README.md#the-outcome).
- **Stepping back is allowed.** If a piece costs more than it gives, the owner says so and it goes: the file is kept as a record and the instructions stop pointing at it. Say it in the decisions page. A project that keeps less of the framework and uses it is in better shape than one that keeps all of it and reads none.

## A project that already adopted

Some projects adopt on a sentence, or move up a version by a list of file edits. The evaluation still pays, looking back, in the same folder:

- **What it took:** points, rounds, and the owner's reading and answers.
- **What it gave, as seen:** each with where it was seen. And what it didn't.
- **What the product delivered in the same rounds.**
- **What "adopt the framework" alone would have done here,** repository by repository: which file it would have overwritten, which test it would have broken, which rule of a repository's own it would have crossed.
- **What a newer version would change,** as an evaluation and not only as the list in [UPGRADING.md](../UPGRADING.md).
- **The same gate:** keep it all, keep part, step back.

## Keep it

- **The agent:** keeps the evaluation's index current while it runs, and records every default it went ahead on.
- **The owner:** answers, confirms or corrects the document review and the requirement candidates, and gives one of the four answers.
- **A second reader.** The agent that will do the adopting writes the evaluation, and looking back it judges its own work. So someone who did none of it reads the evaluation before the gate: the owner, or a session opened for that and given only the folder.
- **After adoption,** the evaluation folder stays. The kb's index links to it as the record of the starting point. Its discovery notes become `docs/DISCOVERY.md`, or that file points to them. Its open questions move into the project's questions file, and its own questions file is closed with a pointer. Nothing in it is rewritten.

## Check it

- Told only "adopt the framework", did the agent produce an evaluation and no other change?
- Does the evaluation folder exist, and did the evaluation change anything outside it? It shouldn't have.
- Was any value from a remote's address, a configuration file or an environment file printed while looking? It shouldn't have been.
- Is there a list of work in flight from before adoption, and does each item say what became of it?
- Does the index list every instruction file and skill a session loads, and which of them govern this project?
- Is every test that reads the project's papers named, and was it run before and after?
- Is every related project named, with whether the framework applies to it?
- Does the document review name the event behind each OBE?
- Does every requirement candidate name its source and kind?
- Does each stage name the product work it arrives with?
- Is the owner's answer recorded in their words: yes, part, later or no, and the round in which the predictions are read back?
- Has someone who did none of the work read the evaluation?
- After adoption: can a new session find the evaluation folder from the kb's index?

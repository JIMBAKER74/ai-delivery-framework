# Prepare: before adopting the framework on a project that already exists

*A first page, written from preparing one complex internal project, and the sister project that serves it, for adoption. It hasn't been used on a second project yet. Expect it to change.*

## Purpose

A new project can start from the quick start in an hour. A project that already exists can't. It has files the agent's instructions may be in, work in flight, history of uneven worth, other repositories it leans on, requirements nobody wrote down as requirements, and people who aren't named yet. Copying the starting files into it before those are known can overwrite something that mattered, and builds the framework on a guess about what the project is.

So adoption on an existing project starts with **preparation**: an evaluation, in a folder of its own, that changes nothing in the project. It finds out what is there, what the framework would change, what it would cost, and where it would and wouldn't help. It ends at a gate: the owner's yes to adopt, and how.

Preparation learns a lot before anything is changed. The folder it leaves is the record of the starting point. When something goes wrong later, it is where "what happened?" begins.

**When.** Any project with history, more than one repository, more than one person with a say, or work inside a company. A new, empty project skips it.

**How much.** The ten steps are for a project with all of those. A project with one repository and one person with a say takes the steps it needs, and its index says which were left out and why. Steps 1, 2, 8 and 10 are never left out: the folder, the work in flight, the reading against the framework, and the owner's yes.

## Set it up

1. **Make the evaluation folder,** beside the project's papers and not inside a codebase's source: `framework_review/`, or a name the owner prefers. Give it an index from the [template](templates/PREPARATION.md), and a questions file in the [template's](../5-decisions/templates/QUESTIONS.md) shape with a series of its own (`FQ`, `FC`), so it can't be confused with the project's. **Change nothing else in the project.** The agent goes ahead on each question's default meanwhile, and says so. Nothing in preparation is outward or hard to undo, so the defaults can carry the work; the record is what matters.
2. **Take stock of work in flight,** in every repository the adoption will touch: commits no remote has, uncommitted files, stashes, worktrees, and a second checkout of the same repository. The file check lists most of it (`work-on-one-machine`). Ask the owner to commit and push what should be kept before adoption starts. Adoption itself happens **on a new branch in each affected repository**, never on top of someone's unfinished work.
3. **Map the workspace, not only the repository.** Repositories, submodules and their parents, worktrees, and copies; the branch each treats as the truth; who decides for each. Then **open a session where the work is done and write down which instruction files it loaded**, including any from a parent folder or a sibling repository, and what each tells an agent to do. Agents read other projects and adopt from them. That isn't wrong, but nobody who owns the work should be surprised by it. What is adopted from elsewhere becomes visible here, and the ways of working are agreed, not inherited by accident.
4. **Find the products, and how projects relate.** Which folder is the product folder: the one that holds what every person with a say needs, and not only the code. A project that is only a codebase may need a folder above it for the papers, or a few folders inside it; the framework doesn't force either. Then the relationships: a sister project with the same owner; a **parent–child pair**, where one project's tools, or its agents' skills, serve another project's work; a neighbour someone else decides for ([3-teams](../3-teams/README.md)). For each related project, ask: **should the framework be applied to it too, together or in turn?**
5. **Find what the agent can reach.** The connected tools it has, such as an issue tracker, a wiki, a code host, a quality scanner or a shared drive, each through whatever connection the agent tool offers. Also the skills it has, and what each tool lets it read or write. Write them down. In preparation they are used **read-only**. Ask the owner for the documents that live elsewhere: a plan, a contract, a spreadsheet, a slide deck. Projects usually have them, and they are given when asked.
6. **Review the documents in bulk.** Skim every folder of papers, and what the tracker and the wiki hold, by dates and context clues. Sort each into: **active** (maintained); **founding** (old, untouched, and still the source of a goal, rule or decision); **partly useful** (useful for a while; name the parts that still hold); **overcome by events (OBE)** (name the event); **record** (logs, evidence: what happened, never what to do). Date the events that overtook things, and read the dates written inside documents: an import or a migration can give a thousand files one commit date. The result is a short reading list for someone starting now, which is what anyone who wants to "just get started" expects the agent to have done.
7. **Discover the requirements.** From the founding and partly useful sources, inside the repository and out (tickets, wiki pages, code and its comments, tests, settings), into a register of candidates, each with its source, kind and currency ([taking over a project](../adapt/taking-over-a-project.md)). From the same sources, collect **candidates for the Always and Never lists**, each with whose words it is. The agent collects; the owner writes the lists.
8. **Read the project against the framework.** Run the file check, with the options the project needs, and go down [what a project has, and when](../kb/maps/WHAT_A_PROJECT_HAS.md) ([8-checks](../8-checks/README.md#checking-the-project-against-the-framework)).
9. **Say what adoption would take, and what it would give.** The changes, in stages, each in points; the owner's part beside each stage, in reading and answers; the path (keep the project's own names and folders where they do the job, or move to the framework's); where the framework is expected to help and where it isn't; and the predictions that will show, later, whether it did.
10. **Ask, then pass the gate.** The questions go to the owner in the evaluation's questions file. The owner's yes to adopt, with the path and the stages, is recorded with their words. That is the gate out of preparation.

## Keep it

- **The agent:** keeps the evaluation's index current while preparation runs, and records every default it went ahead on.
- **The owner:** answers, confirms or corrects the document review and the requirement candidates, and says yes or no to adopting.
- **After adoption,** the evaluation folder stays. The kb's index links to it as the record of the starting point. Its discovery notes become `docs/DISCOVERY.md`, or that file points to them. Its open questions move into the project's questions file, and its own questions file is closed with a pointer. Nothing in it is rewritten.

## Check it

- Does the evaluation folder exist, and did preparation change anything outside it? It shouldn't have.
- Is there a list of work in flight from before adoption, and does each item say what became of it?
- Does the index list every instruction file a session loads, and which of them govern this project?
- Is every related project named, with whether the framework applies to it?
- Does the document review name the event behind each OBE?
- Does every requirement candidate name its source and kind?
- Is the owner's yes to adopt recorded with their words, the path and the stages?
- After adoption: can a new session find the evaluation folder from the kb's index?

# One team to many

## Purpose

Say how much structure each size of project needs, and what breaks at each step up. Move up a size only when the current one is failing.

## Four shapes

### 1. One owner, one agent, one repository

The starting shape, and enough for most projects.

- **Files:** the nine starting files.
- **Talk:** the owner and one agent, through one questions file. Anyone else who answers does so by name.
- **What breaks first:** the questions file starts holding several products, or one session can no longer read enough at the start to work well.

### 2. One repository, several teams

Several agent sessions, each with a standing scope, in one repository. A document project with a writing team, a research team and a publishing team is this shape; so is a small product with an app team and a marketing team.

- **Add:** a folder per team; a questions file and a kb folder in each; the table of teams and the rules between them in `kb/WAYS_OF_WORKING.md`; a thin index at the top that joins the teams' kbs.
- **Talk:** each team asks the owner in its own file. Teams tell each other facts through the kb and through notes.
- **What breaks first:** two sessions edit the same file; a team fixes something in another team's folder; a fact is kept in two teams' folders and they drift. The one-home rule and "another team's folder is not changed" are what prevent it.
- **Commits:** each team commits its own files by name. Never "commit everything": the working folder holds other teams' unfinished work.

### 3. A hub and several repositories

A product with separately built parts: apps, a server, a website, each in its own repository, each with its own team.

- **Add:** a **hub repository** that holds the papers no single codebase owns: the product page, the cross-team index, the contracts, the release gate, the notes between teams. The code repositories sit beside it or inside it as their own repositories. A hub team owns it.
- **For each repository, the hub's index names the branch that holds the current truth.** A copy inside the hub that is pinned to a commit says so in its row, with the date of the pin. A pinned copy can be months behind the branch where the work is, and nothing in it says so.
- **A pin can be on purpose: the product team's statement of what is released.** If it is, say so. It then moves only in a hub commit that does nothing else and adds a row to the release record, and a checkout that has left its pin is a question for the product team (should the pin move?), not a fault.
- **Say which branch is the release, and how work reaches it.** A main branch that isn't the release, and nobody having said so, is a common cause of two teams meaning different things by "current".
- **Where the product's output is data that decisions are made from, a release is the build that made the data,** with the code, the settings and the inputs it used. The pinned commits are one part of that record.
- **A repository someone else keeps is a neighbour** ([3-teams](../3-teams/README.md)): the hub holds its contract and who decides for it, and nothing is added inside it.
- **Each code repository the owner directs** carries its own `AGENTS.md`, its own always-list and its own kb, so it's complete if opened alone. It doesn't rely on anything being loaded from the hub.
- **Which of the nine starting files each repository keeps:**

  | File | One per repository | One at the hub, linked from each repository's instructions |
  |---|---|---|
  | The agent's instructions, with the always-list | yes | |
  | The questions file | yes | |
  | Decisions, lessons, assumptions | yes | |
  | The focus page | a paragraph of its own | the project's goals |
  | The kb index | its own | the index that joins them |
  | The product page | | yes |
  | The effort ledger | | yes, with a team column; each team writes its own rows |

  Tell the check script where the hub is (`--hub`), and it counts a file kept there as found. The ledger may be one per repository instead, where the teams are assigned and estimate apart.
- **Who writes a repository's starting files.** The hub's team writes the first draft of each, in one sitting, so they agree with each other and say whose each decision is. It reads the repository's own rules first, and a rule or a test there outranks the template. It writes what the papers show, and marks what it did not run. The draft goes on a branch. The team takes ownership in its first round, which is a takeover round: it runs the thing, corrects the draft, and from then on the files are its own.
- **A repository the owner directs that someone else still writes to** (a fork you pull from): the team's files go in a folder of their own that the other party doesn't have, nothing of theirs is edited, and the first message of every session names the team's instruction file, because the tool will load the other one.
- **Talk:** contracts are the interface. A team reads the contract, not the other team's code. Notes go in the hub, one file per direction.
- **Releases:** each product versions on its own. The contract's version, not the app's, decides what works with what.
- **What breaks first:**
  - A rule that lives in the hub isn't loaded by a session opened in a code repository. So what must always hold is copied into each repository's own instructions, and the copies are compared at every kb update. No script for that ships here yet. One project wrote its own: it takes each product-wide ground rule from the hub's file and looks for the owner's quoted words in each repository's instructions.
  - A path that reaches from one repository into another breaks when either moves. Paths to a neighbour live in one file per repository, and everything else names the neighbour by a short name that file explains. A whole path from the top of your machine can't go on a public page at all.
  - Agent tools handle nested repositories unevenly. Before relying on a layout, open a session in each repository and confirm what it loads, and which branch it is on, when a session is first assigned to that repository. Nothing requires the sessions to open together, or at all.
  - The hub starts managing the spokes. It shouldn't: it owns what's shared and the gate, not their work.

### 4. Several people who answer, and several owners

Nothing above depends on one person answering every question. It depends on each answer coming from a person, on knowing who, and on one person signing off each product's requirements ([who answers, and who signs off](../5-decisions/README.md#who-answers-and-who-signs-off)).

- **Several people answering for one product:** the product page names each, with the kinds of question that are theirs. Each answer carries its name. The owner signs off at the gates.
- **Several owners:** one for each product or team, written in the teams table. Each signs off their own product's requirements. Where two products meet, the contract between them is what both owners agreed, and a tie goes to whoever the teams table names for it.
- **Talk:** each person answers in the questions file of the team that asked. A question for someone outside the team's usual answerer says who it is for.
- **What breaks first, by hand:** the same question reaches two people in two files; an answer sits unseen because the person it was for doesn't open the repository; nobody can see at once what waits on whom. This is where the toolset is aimed ([what is being worked on](../ROADMAP.md)).

On the first projects one person owned every product and answered the questions. That was how those projects were staffed, not a rule. A project with several owners hasn't been run yet.

### Beside these: a project whose tools serve another

One project can be a tool for another's work, and not only as a deployed application: its agents' skills, rules and data recipes may be how another project's agents do their job. Call them **parent and child**: the child serves the parent. Each keeps its own kb, questions and owner. Between them:

- **A contract** for what crosses: the files one writes and the other reads, and their shape.
- **One home for shared material.** A folder both work in (test folders, say) has one home; the other links to it.
- **Its instructions are a neighbour's.** A child's instruction file loaded into the parent's sessions is information there, not a rule ([preparing](../0-start/preparing.md), step 3).
- **Preparation asks** whether the framework is applied to the child too, together with the parent or after it.

### Beside these: several projects, one owner

Separate projects, each with its own repository, its own team and its own kb, that share an owner and some facts: the same company, the same product names, the same dates. It isn't shape 3: none of them is a part of another, so there is no hub team, and nobody owns what they share unless the owner says who does.

- **Add:** in each project's README, where another project's team leaves it a note. For each fact more than one project publishes, one home, which the owner names; the others copy from it and say where they copied from.
- **Talk:** notes, in the receiving project's notes folder, kept by the team that sends them. A team that waits on another project says so ([3-teams](../3-teams/README.md)).
- **What breaks first:** two projects publish different answers for the same fact, and each is right by its own papers.

## Moving a project

When a project or a repository moves to a new folder:

1. **Before the move, stop what runs from the old place,** and write down what was running. A server left running keeps answering from a folder that has gone, and nothing looks wrong until someone opens a page.
2. **A remote's address, a git config and an environment file can hold a credential.** Mask them before printing one into a report or a conversation, and don't carry them to the new place: issue new ones there.
3. Search every paper and script for the old path, in this project and in every project that names it, including paths written as code and commands written out for the owner. A link check finds links; it doesn't find paths in scripts or in prose.
4. Put each path to a neighbour in the one file its repository keeps for them. After the next move, one line changes.
5. Open a session in the new place and confirm which instruction files it loads.
6. Start what was stopped, and open one page or run one command from each.
7. Tell every team that reads from the old place, in one note: where it was, where it is, what you checked. A conversation that was open during the move still holds the old folder: the owner attaches the new one, and that session checks its paths before its first command.

### A project that leaves its parent

A project that began inside another project's folder and moves out to a repository of its own:

1. **List the rules that reached it only by where its folder sat:** a parent's instruction file, a parent's always-list, a tool's memory kept for the parent. Each is written into the project's own instructions before the move, or it stops holding the day the folder moves and nothing says so.
2. **Take frozen copies of what it leaves behind and still needs:** the questions, decisions and lessons as they stood, in a folder marked as a record and never edited. The live files stay with the project it left.
3. **Start its own number series** for questions, decisions and ledger rows. Ids it was given keep their numbers.
4. **Tell the project it left, in one note:** what moved, what was copied, and what now points at nothing there.
5. **Its first round builds nothing.** It is a takeover round ([3-teams](../3-teams/README.md), set it up, step 6).

### Retiring a second copy

When two copies of a repository are on one machine and the older is to go, the older one usually holds things no remote has. Before it's removed, list each of these, by name:

- for every branch, the commits no remote has;
- stashes;
- changed and untracked files;
- files git ignores that hold state: a database, an environment file, outputs of a run;
- worktrees whose parent is this copy.

Each is pushed, moved, or given up by the owner, by name. Then rename the folder, wait, and delete it on the owner's yes.

## Set it up

Start at shape 1. When you move up, do the "Add" list for the new shape in one round, and write in `kb/DECISIONS.md` which failure prompted it.

## Keep it

The hub (or the one agent, at shape 1) re-reads this page when a new team or repository is proposed, and names the failure that justifies it.

## Check it

- Does every folder have exactly one owning team?
- Opened alone, does each repository tell an agent everything it must always hold?
- Is there any team that exists only as a conversation, with no folder and no files?
- Search the project for whole paths to a neighbour: are the hits in one file per repository?
- For each repository the hub names: is the copy you'd open on the branch the index says holds the truth?
- For a retired copy: does the round's record list what it held that no remote had, and where each went?
- Is any work on one machine only: a commit no remote has, a changed file in a worktree, a stash? The check script lists them (`work-on-one-machine`).
- Search the round's record for the shape of a token or a password. There should be none.
- Pick one fact that two of the owner's projects publish: can each say where it's kept?

# One team to many

## Purpose

Say how much structure each size of project needs, and what breaks at each step up. Move up a size only when the current one is failing.

## Four shapes

### 1. One owner, one agent, one repository

The starting shape, and enough for most projects.

- **Files:** the nine starting files.
- **Talk:** the owner and one agent, through one questions file.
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
- **Each code repository** carries its own `AGENTS.md`, its own always-list and its own kb, so it's complete if opened alone. It doesn't rely on anything being loaded from the hub.
- **Talk:** contracts are the interface. A team reads the contract, not the other team's code. Notes go in the hub, one file per direction.
- **Releases:** each product versions on its own. The contract's version, not the app's, decides what works with what.
- **What breaks first:**
  - A rule that lives in the hub isn't loaded by a session opened in a code repository. So what must always hold is copied into each repository's own instructions, and a check compares the copies.
  - A path that reaches from one repository into another breaks when either moves. Keep such paths few and in one place, and write them so a check can read them.
  - Agent tools handle nested repositories unevenly. Before relying on a layout, open a session in each repository and confirm what it loads.
  - The hub starts managing the spokes. It shouldn't: it owns what's shared and the gate, not their work.

### 4. Several owners

Not covered yet. Everything above depends on one voice answering. With several decision-makers, the minimum is one named decider per domain, written in the teams table, and one of them breaking ties. This shape is unproven here.

## Moving a project

When a project or a repository moves to a new folder:

1. Search every paper and script for the old path, including paths written as code. A link check finds links; it doesn't find paths in scripts or in prose.
2. Stop anything running from the old place.
3. Open a session in the new place and confirm which instruction files it loads.
4. Tell every team that reads from the old place, in one note: where it was, where it is, what you checked.

## Set it up

Start at shape 1. When you move up, do the "Add" list for the new shape in one round, and write in `kb/DECISIONS.md` which failure prompted it.

## Keep it

The hub (or the one agent, at shape 1) re-reads this page when a new team or repository is proposed, and names the failure that justifies it.

## Check it

- Does every folder have exactly one owning team?
- Opened alone, does each repository tell an agent everything it must always hold?
- Is there any team that exists only as a conversation, with no folder and no files?

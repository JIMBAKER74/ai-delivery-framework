# [Project]: the knowledge base

**What is already known is written down here. Look before you work it out again.**

*Read this page, then [FOCUS.md](FOCUS.md), then the map for what you're working on. Last changed [date].*

## Start here

| If you need | Read |
|---|---|
| What matters now, and what waits on the owner | [FOCUS.md](FOCUS.md) |
| What the product is | `docs/PRODUCT.md` |
| What the owner decided, in their words | [DECISIONS.md](../../5-decisions/templates/DECISIONS.md) |
| Where a file is | The maps below |
| What went wrong before | [LESSONS.md](../../5-decisions/templates/LESSONS.md) |
| What was assumed | [ASSUMPTIONS.md](../../5-decisions/templates/ASSUMPTIONS.md) |

## The domains

*One owner each. Mapped to the depth each needs: a sparse domain is a row here, a dense one has its own map.*

| ID | Domain | Where | Size | Owner | Map | Rules |
|---|---|---|---|---|---|---|
| `[ID]` | [what it holds] | `[folder/]` | [about n files] | [team] | [maps/NAME.md, or "this row"] | [rules/NAME.md, or "none yet"] |

## The rules

- **One home.** A file or a fact lives in one place: with the team that changes it. Everything else links to it.
- **IDs** are the domain, then a node per level it needs: `[ID.NODE]`. Never reused.
- **This kb holds what is true now.** Not questions, drafts or history.
- **A rule is filed with its domain.** Read the rules of the domain you're working in. Only what applies to every piece of work is in the agent's instruction file.

## Keeping it true

| When | What |
|---|---|
| Every round | The team's part of the focus page |
| A file or folder is created, moved or retired | Its map row, the same round |
| The owner decides something lasting | A row in the decisions page |
| Before every report | Run the project check |
| The work gets less focused after a long stretch of change | A kb update first: maps against the disk, rules against the decisions |
| Things can't be found in a folder | Its own `README.md` index |

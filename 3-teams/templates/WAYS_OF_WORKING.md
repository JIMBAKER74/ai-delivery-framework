# [Project]: ways of working

*How the teams work, with the owner and with each other. Short on purpose. Last changed [date].*

## The teams

*A team is a scope, a folder and its files. A conversation is not the team.*

| Team | Owns | Asks the owner in | Its rounds are recorded in | Its kb | Who works there now |
|---|---|---|---|---|---|
| [team] | `[folder/]`: [what] | `[file]` | `[file]` | `[folder/kb/]` | [its own session / the hub's session, until the owner assigns one] |

**The hub:** [team], which owns [the shared index, the product page, the release gate].

**Who answers for the owner:** [nobody / name: for which kinds of question, until when; the row in `kb/DECISIONS.md`].

**Neighbours** *(parts someone else keeps; nothing is added inside them)*: [part]: [who decides for it, in the owner's words, with the date]; its contract is `[file]`.

## Rules every team keeps

- Another team's folder is not changed. A fault found there is told to that team.
- One fact, one place. Link to it.
- A question for the owner goes in the team's own questions file.
- Nothing published, submitted or sent outside the project, and nothing pushed to a public place, without the owner's yes in that round. A push to the project's own private remote follows the owner's standing rule, if there is one, quoted in `kb/DECISIONS.md`.
- Teams don't assign each other work. A request for work goes to the owner.
- Work is on a branch that is pushed the day it's made. Which branch is the release, and how work reaches it: [the owner's rule].
- [project-specific rule]

## Between teams

- **A fact another team uses:** when it changes, its owner tells each user: what changed, from what to what, and where the record is.
- **A wait on another team:** the waiting team says so in a note the day the wait starts, and the other team tells it when the thing is published, finished or moved.
- **A note** goes in `docs/notes/[FROM]_TO_[TO].md`: the situation first, then the one thing told or asked.
- **Where two teams build against each other,** the contract is `[file]`.

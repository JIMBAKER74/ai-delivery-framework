# Teams and how they talk

## Purpose

Split work between agents without losing the one voice that decides. A second agent session doesn't share the first one's memory, so everything that crosses between them has to be written, and each has to know what is its to change.

## What a team is

A team is **a scope, a folder, and its files**: its questions file, its part of the knowledge base, its row in the ledger. It is not a conversation. Sessions come and go; a session that takes up a team's work reads the team's files and is the team for as long as it works.

What a session knows that isn't in the team's files is lost when it ends. If a second team needs a fact, it's written into the knowledge base, not passed along in conversation.

## When to split

Stay with one agent until one of these is true:

| Sign | Split into |
|---|---|
| Two parts of a system are built against an interface (an app and a server; a site and its content) | A team for each side, with a contract between them |
| One questions file is holding several products, and answers for one are read as applying to another | A team for each product |
| The work no longer fits in what one session can read at the start | Teams by area, and a hub that holds what they share |
| A kind of work needs a different stance (marketing copy, a policy review, a release gate) | A team for that kind of work |

Each split has a cost: more notes, more places for a decision to be missed. Don't split for speed alone.

## Set it up

1. **Name each team and what it owns,** in one table in `kb/WAYS_OF_WORKING.md` ([template](../templates/WAYS_OF_WORKING.md)): its folder, its questions file, where its rounds are recorded.
2. **One team is the hub** once there are three or more. It owns what the others share: the project's knowledge-base index, the product page, the release gate, and anything that belongs to no single team. The others are spokes. The hub doesn't do their work or manage their releases.
3. **Give each team its own questions file,** with its own number series, and its own kb folder with the same parts as every other team's.
4. **The owner's first message to a session names its team.** A session that isn't sure asks before it works.
5. **Where two teams build against each other, write the contract** ([template](../templates/CONTRACT.md)): what each side provides, in enough detail to build against. Once a need is written there, assume the other side will do it.

## The rules between teams

- **Another team's folder is not changed.** A fault found there is told to that team, not fixed.
- **The contract is the boundary.** A team doesn't read another team's internals to work out what to expect, and doesn't advise on them. It states what it needs and reports only failures it has tested.
- **Teams don't assign each other work.** A request for work goes to the owner. A team may tell another a fact, ask it a question, or record a need in the contract.
- **One fact, one home.** The team that has to change a fact when it changes owns it. Others link to it. The owner of a fact tells its users when it changes: what changed, from what to what, and where the record is.
- **A note says the situation first,** then the one thing asked or told, and whether an answer is needed. It goes in a file the other team reads at the start of a round ([template](../templates/TEAM_NOTES.md)), one file per direction, newest first. A message sent between sessions is a convenience; the file is the record.
- **An item leaves the active notes by handshake:** one side marks it for archive, the other agrees or keeps it.
- **Before building something a note sends to another team, read that team's file first.** Never change the shape of what was agreed without saying so.

## Sub-agents

A sub-agent is a helper a session starts for one task. It sees only its brief.

- Every brief starts with the owner's requirements, the always-list included.
- A sub-agent researches, searches, drafts and checks. It doesn't write a rule, a requirement or a promise.
- What comes back is read against the owner's words, not taken from its summary. A finding stays "the research suggests" until the owner's word makes it a requirement.
- Test a sub-agent's claim against the facts before passing it on. It returns mistakes in the same confident voice as findings.

## Keep it

- **Each team,** every round: its focus paragraph, its map rows, its ledger rows, its notes to others.
- **The hub,** every round: the project index, and a read of every team's notes for anything nobody has picked up.
- **The owner:** names the team at the start of a session; answers each team in its own file.

## Check it

- Every folder has one owning team in the table, and no folder has two.
- Every open note names who it waits on.
- No team's last round changed files in another team's folder.
- A fact used by two teams exists in one place.
- For a team whose notes haven't been read in two rounds, the hub says so in its report.

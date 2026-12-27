# Contributing

This framework changes when something happens on a project that it didn't cover, or covered wrongly. It doesn't change because something sounds like a good idea.

## A contribution has four parts

1. **What happened,** on which kind of project (software or documents; one team or several). No private names or details: describe the situation.
2. **What the framework said,** with the page, or that it said nothing.
3. **The change:** the smallest edit to one page that would have made the difference. An instruction, not a story.
4. **How you'd check it:** a line for the page's "Check it" part, a file check, or an eval case.

Put the history in the commit message and one line in [CHANGELOG.md](CHANGELOG.md). The page itself stays instructions.

**The outcome of a release is a contribution too,** and the one we'd most like: the four lines of [the outcome](7-quality/templates/OUTCOME.md) from a product you shipped with this framework, with what fell short. No private names needed. It is how [what it has delivered](research/results.md) grows past one owner's products.

## What the pages must keep

- **The four parts:** Purpose, Set it up, Keep it, Check it.
- **How, not an example to learn from.** If a reader has to work out the rule from a case, write the rule.
- **Plain words.** Say what a person does and sees.
- **No project's private details.** Run `bash tools/check_public.sh` before every commit.
- **Templates hold their shape and nothing else.** No example entries to delete.
- **The kb is kept in the same commit.** A page, template, script or case that is added, moved or removed gets its row in [`kb/maps/BY_SUBJECT.md`](kb/maps/BY_SUBJECT.md), and a renamed section is followed in every map. `python3 tools/check_kb.py` fails on a missing row or a link that no longer lands.
- **No number the owner didn't set.** A threshold (how many, how old, how long) is the project's to choose. Say what to look at and let the project set the figure.

## Who changes the pages

One team keeps this repo and makes every change to it. A team that uses the framework doesn't edit these pages; it sends a note. That's the framework's own rule for any folder: one owner, and a fault found there is told, not fixed ([3-teams](3-teams/README.md)).

## How a team sends feedback

The same way teams talk on a project run this way: one notes file per direction, newest first, the situation before the ask ([template](3-teams/templates/TEAM_NOTES.md)).

- **Your notes to the framework** go in `team_feedback/<YOUR TEAM>_TO_FRAMEWORK.md`, in this repo's folder. You keep that file. Each note is one contribution in the four parts above.
- **The reply** is written under each note by the team that keeps the pages: taken, changed, or not taken and why, with the page it went to.
- **Notes from the framework to your team** go where your team already reads its notes, in your own project.
- `team_feedback/` is ignored by git, because this repo is public and a note may name your project. That's the one difference from a project's own notes folder. Nothing in it is ever committed: the change reaches the pages with the private names taken out.

## Reviewing it

This is version 1.0.0, the first published. The most useful review answers these:

- **Start a project from `0-start` alone.** Where did you have to guess?
- **Find your own project's hardest week in these pages.** Would following them have changed it? If not, what's missing?
- **Teams and contracts** (`3-teams`): does this match how your teams really talk? What rule do you keep that isn't here?
- **The lifecycle's gates** (`1-lifecycle`): are these the conditions you'd want before moving on? Which would you have failed?
- **Several repositories** (`adapt/one-team-to-many.md`): what broke for you that isn't listed?
- **Anything here you'd refuse to do,** and why.
- **Stakeholders** (`stakeholders`): the newest page. Who on your project has a say and isn't the owner? Could they follow the work from what this page gives them?
- **Any number here that isn't yours:** a threshold, a count, a limit that your project would set differently.

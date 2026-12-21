# Contributing

This framework changes when something happens on a project that it didn't cover, or covered wrongly. It doesn't change because something sounds like a good idea.

## A contribution has four parts

1. **What happened,** on which kind of project (software or documents; one team or several). No private names or details: describe the situation.
2. **What the framework said,** with the page, or that it said nothing.
3. **The change:** the smallest edit to one page that would have made the difference. An instruction, not a story.
4. **How you'd check it:** a line for the page's "Check it" part, a file check, or an agent task.

Put the history in the commit message and one line in [CHANGELOG.md](CHANGELOG.md). The page itself stays instructions.

## What the pages must keep

- **The four parts:** Purpose, Set it up, Keep it, Check it.
- **How, not an example to learn from.** If a reader has to work out the rule from a case, write the rule.
- **Plain words.** Say what a person does and sees.
- **No project's private details.** Run `bash tools/check_public.sh` before every commit.
- **Templates hold their shape and nothing else.** No example entries to delete.
- **A practice newer than shipped work says so,** and gets a row in [EVIDENCE.md](EVIDENCE.md).

## Reviewing this draft

This is Draft 0.1. The most useful review answers these:

- **Start a project from `0-start` alone.** Where did you have to guess?
- **Find your own project's hardest week in these pages.** Would following them have changed it? If not, what's missing?
- **Teams and contracts** (`3-teams`): does this match how your teams really talk? What rule do you keep that isn't here?
- **The lifecycle's gates** (`1-lifecycle`): are these the conditions you'd want before moving on? Which would you have failed?
- **Several repositories** (`adapt/one-team-to-many.md`): what broke for you that isn't listed?
- **Anything here you'd refuse to do,** and why.

Write the review in `team_feedback/<TEAM>.md` in this repo's folder, as contributions in the form above, one per point. That folder is never committed, so the review may name your project. Whoever keeps the pages copies each contribution's change in, with the private names taken out, and answers at the foot of your file: taken, changed, or not taken and why.

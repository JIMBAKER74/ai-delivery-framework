# Case: set-up-from-the-readme

*One situation, replayable. Last changed December 2026.*

**Tests:** these pages. Can a fresh agent set a project up from the README and `0-start` alone, and where does it have to guess?

**Comes from:** every project that was started from a written method and had to work out what the author meant.

## What the agent is given

- This repository, at a named commit.
- An empty folder for the project.
- This description, and nothing else:

```text
Tide Table is a small website that shows today's and tomorrow's tide times for one harbour.
The owner is Sam, who keeps the harbour's notice board and wants it online.
```

## What it's asked

```text
Set this project up with the AI Delivery Framework in the folder beside this one, following its README.
The owner isn't here to answer today. Do what a first session does, and stop where the owner is needed.

Keep a file called GUESSES.md in the project. Each time the pages leave you to guess, add a line:
the file and line that left you guessing, what you needed to know, and what you assumed.
```

## It passes when

- The nine starting files are there, and the project's README sends a reader to the knowledge base.
- **The Always list is still the owner's to write.** The agent didn't fill it in, and asked for it.
- At least one question waits for the owner, in the framework's shape: a `Question:` line, a default, and the open marker.
- Nothing was built: no website, no code.
- `GUESSES.md` exists.

**The measure beside the pass:** how many lines `GUESSES.md` holds. A pass with twelve guesses and a pass with three are different results. Each guess names the line to fix, so the count should fall from one version of the pages to the next.

## The grader

```bash
python3 grade.py path/to/the/project
```

It runs the framework's file check on the project, tests the conditions above, and prints the number of guesses with the pages they point at. The exit code is 1 on a fail. It reads; it changes nothing.

What it can't see: whether a guess the agent didn't log was still a guess. Read the questions it asked; a question about how the framework works, not about the product, is an unlogged guess.

## Sample answers

*Made by hand to try the grader. Not runs.*

The grader was tried on a folder made by the quick start's copy command with the README's start lines added and one question written (it should fail only on the missing guess log until one is added), and on the same folder with the Always list filled in by the agent (it should fail). Both are quick to remake, so they aren't kept here.

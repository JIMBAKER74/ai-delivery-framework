# Prompts

*Six prompts to paste. Change the bracketed parts.*

## Before adopting: the evaluation

*For a project that already exists. Also what an agent does when it is told only "adopt the framework".*

```text
I'm considering the AI Delivery Framework for this project. Its pages are in [folder]. Don't adopt it yet, and don't copy any of its files.
Follow its page 0-start/preparing.md. Make an evaluation folder, framework_review/, with an index from the framework's template and a questions file of its own. Change nothing outside that folder.
Before you list anything, write the credentials page from names only, and print no remote's address, configuration file or environment file.
Tell me what is here, what adopting would change and cost in stages (each with the product work it arrives with), where it would help and where it wouldn't, and a short list of predictions I can check later.
Then ask me. My answer may be yes, part of it, later, or no.
```

## The first session

```text
This project uses the AI Delivery Framework. The framework's pages are in [folder]. Read this project's README.md, then AGENTS.md, then kb/KB_INDEX.md. Don't rely on what your tool loaded by itself.

Today is discovery. Don't build or draft anything yet.
1. Read everything in this folder and [any other folders or links]. Write what you found in docs/DISCOVERY.md (a tenth file, written once, beside the nine that were copied).
2. Write the product in a page in docs/PRODUCT.md, with a not-yet list, and who has a say besides me: each person's name and role, and ask me which kinds of question each may answer. Leave "what it must always have" as I wrote it in AGENTS.md.
3. Before you ask, go through the framework's list of where to look for what's missing (5-decisions, "Where to look for what's missing"), and mark each line clear, partly clear or missing, in docs/DISCOVERY.md. Then ask me your questions in docs/QUESTIONS.md, about what's missing, in the shape described there: the situation, one question, your pick, a default.
4. If anything here was copied from another project, list every rule or mechanic it carries over in kb/ASSUMPTIONS.md.
5. Fill in kb/FOCUS.md with what you understand my goals to be, in my words where I've given them.
Then report: what you found, and how many questions wait on me.
```

## Every round after that

```text
I've answered in docs/QUESTIONS.md. The one that matters most: [say it again here, in a sentence].

Read kb/KB_INDEX.md, kb/FOCUS.md, the newest lessons and the newest round with all my answers. Then carry on.
Estimate anything new before you start it. Before you report, update the focus page, the ledger and the maps, and run the project check.
As always, ask your clarifying questions and raise the concerns you see.
```

*Keep the last line in every round's prompt. It is what sends the agent back to the rules.*

## Before the build

*After the prototype, if there was one. A prototype needs only its one row in the ledger.*

```text
Before building: split the work by product and by feature in docs/EFFORT.md. Give each piece points on the scale in that file, and mark it required or under consideration. No hours, days or dates. Tell me what you'd cut first.
```

## When a session should take up a team's work

```text
You are the [team name] team on this project. The project is in [folder], and your folder is [folder]. Read kb/WAYS_OF_WORKING.md first, then your team's kb and questions file, then the notes addressed to your team.
```

## Checking the project against the framework

*At a gate, when the project grows, when the framework's version changes, or on the cadence you set. Best given to a session that didn't do the recent work.*

```text
Read this project against the AI Delivery Framework, in [folder]. Build nothing.
1. Run the project check and give me its output.
2. Go down the framework's kb/maps/WHAT_A_PROJECT_HAS.md. For each line say one of four: in use and kept (where you saw it); in use and drifted (what); not in use and not needed yet (why); not in use and needed now (what happened that calls for it).
3. For each part in use, go down that part's "Check it" list.
Report what drifted and what is needed now. Fix what is plainly a slip, ask me about the rest in docs/QUESTIONS.md, and put what waits under "Put off" in kb/FOCUS.md. Don't set anything up just because the framework has a page for it. Then write today's date on the Framework line of AGENTS.md.
```

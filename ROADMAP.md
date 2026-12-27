# What is being worked on

*December 2026. Nothing on this page is practice yet. Each item says what exists today and what is being tried. Items move into the pages when they have been used on a project, or are dropped.*

## 1. The work of answering

**The caveat first.** This framework moves the person's effort from reviewing what agents produce to answering what agents ask. That is where the product decisions are, so it is the right place for the effort. It is still effort. On a busy round the owner can spend an hour answering, and a person who is asked too much stops reading. We don't think the answer is to skip the questions, or to have an agent answer them in the owner's place: either way the hard questions arrive later, when they cost more.

**What the pages do about it today:**

- The agent searches the owner's earlier answers before it asks ([5-decisions](5-decisions/README.md)).
- Every question has a default, so a good one costs the owner a word.
- The check prints how much the newest round asks the owner to read, and the owner says when it is too much ([8-checks](8-checks/README.md)).
- A hub may join two teams' questions that are the same question, and may improve a default. It never answers for the owner ([3-teams](3-teams/README.md)).

**What is being tried,** from other fields ([research](research/who-else.md)):

- **A back-brief.** Before building, the agent says in a few lines of its own what it understood was wanted, and why. The owner corrects that, which is quicker than answering ten questions, and it catches the misreading the agent didn't know it had made.
- **A stop for goals, a default for details.** A question about what is wanted stops the work. A question about a detail carries on with its default.
- **A list, agreed once, of the kinds of small gap an agent may fill without asking.** Everything filled under it is logged and signed off together.
- **A needed-by date on a question,** and "answered" kept apart from "closed".

## 2. Checks that don't need the owner

Version 1.0.0 says a requirement becomes an eval ([9-evals](9-evals/README.md)). What exists: the rule names its check, the file check lists rules that name nothing, and five cases have graders. The first runs are recorded ([results](9-evals/RESULTS.md)). What doesn't exist yet: a reader-who-didn't-build that runs on a cadence without someone starting it, with a prompt for it and a place for its verdict.

## 3. A project says what kind it is

A prototype, a product meant to grow, an existing product taken in, work inside a company with its own reviews: each needs different things on its first day. Today the check asks all of them for the same nine files. It should ask for what the kind needs, without the set-up becoming an interview.

## 4. More than one person who decides

Everything here depends on one voice answering. Stakeholders are heard ([stakeholders](stakeholders/README.md)); several deciders are not yet covered.

## 5. Planning as a guardrail

The engineering method is left to the agent tool on purpose. Not every model plans well. Where an agent is shown to plan badly, a planning method could be added as a guardrail, or as an eval that fills the hole. Open, and it may depend on the application.

## 6. The toolset

The pages work with plain files. Plain files can't let a person point at part of a screen, don't tell anyone that something changed, and leave the record to be kept by hand. A toolset is being designed for that, in four parts:

- **Review** for people who aren't engineers: open a document, a diagram or a running screen at a named version, point at part of it, say what you think, and see what became of it.
- **Questions and decisions:** the owner's questions, answers, decisions and assumptions, and the effort beside them.
- **Conversations** between people and agents, with who is present and what is waiting.
- **A record** that ties what was said to what was decided and what was changed, with no central server. Version control sits underneath, and the person using it never has to see it.

Nothing is released. Where a working tool already does a part well, the plan is to use it and not to build another ([research](research/who-else.md)).

## 7. Runs in a clean session, and by other people

**Today:** the five eval cases have been run by an agent twelve times, all passes ([results](9-evals/RESULTS.md)). Those runs were made from the session that keeps this framework, which carries its owner's standing instructions.

**Being tried:** a run from a session that holds only a case's files; the same case without the framework's files, to see the difference; and a second agent tool. The set-up case counts the places where the pages leave an agent guessing: thirty in each of its first two runs. The pages were mended from those, and the next run's count is the test.

## 8. The weight of the first day on a small project

**Today:** a fresh reader set up a small internal tool from these pages. After two rounds, with nothing built, the project held fourteen files and about 7,400 words, and its owner had about 9,000 words to read on day one. Six of its thirteen first questions came from the framework and not from the tool.

**Being tried:** a lighter start for a small project: which of the starting files can wait until the work needs them, and a first round that asks only what the product can't go on without. The set-up case's count of guesses is the measure.


# What changed

Newest first. Each entry says what changed and what prompted it.

## 1.1.0, December 2026

Most of this version came from projects reading and using 1.0.1: a running project inside a company that evaluated the framework before adopting it, a hub of five teams, a document project, and the team building the toolset. What a set-up project changes by hand: [UPGRADING.md](UPGRADING.md).

**Adopting**

- **Evaluate before adopting** ([0-start/preparing.md](0-start/preparing.md), with an index [template](0-start/templates/PREPARATION.md) and a [prompt](2-ways-of-working/templates/PROMPTS.md)). "Adopt the framework" is a request to evaluate first, on every project: a few lines on a new one, a folder of its own on one that already exists, and the same folder looking back on one that adopted without it. The evaluation changes nothing else. It covers work in flight, the workspace and what a session loads, related projects, connected tools, the old documents sorted by whether they still hold, the requirements nobody wrote down, what adopting would take in stages and what it would give, and predictions that are read back later. The owner's answer may be yes, part, later or no, and stepping back afterwards is allowed. *Prompted by the owner: nobody should assume that saying "adopt the framework" will be a good thing; and by three evaluations.*
- **What the evaluation looks for first:** no remote's address, configuration file or environment file is read unmasked; each repository's rules on running things are read before anything is run; tests that read a repository's papers are found and run before and after; each stage names the product work it arrives with; someone who did none of the work reads the evaluation. *Prompted by a project that adopted without one, looking back.*
- **Adoption doesn't require restructuring** (`0-start`): a project keeps its own names where they do a framework file's job. A codebase on its own may need a product folder. *Prompted by an owner's answer.*
- **Taking over a project whose requirements aren't written** ([adapt](adapt/taking-over-a-project.md), with a register [template](adapt/templates/RECOVERED_REQUIREMENTS.md)). Each recovered requirement says where it came from and what kind of source that is. What the built thing does is a fact about now, not a requirement. Nothing recovered becomes a rule until a person confirms it.
- **Inside a company** ([adapt](adapt/inside-a-company.md)): company controls are outside bodies; approvers who don't read the files are named, or a concern says what waits on the name; the workspace is mapped, including instruction files and skills a tool loads from elsewhere; work done with the product gets its own product line; the name and address on commits are set before the first one.
- **The quick start never overwrites** (`cp -n`) and says where the framework may sit.

**After a release**

- **Operating is sustainment** ([1-lifecycle](1-lifecycle/README.md#after-a-release-operate-and-iterate)). A released product is never static, whether or not another version follows, and its upkeep is work done in rounds. A product's line says "sustained as it is" or "a next version is expected". The pages no longer call a product "done". *Prompted by the owner: "done" sounds static, and operating a codebase still requires maintenance.*
- **Staying current is the project's choice** ([UPGRADING.md](UPGRADING.md)). Nothing requires a project to move to a newer version. *Prompted by the owner.*

**Teams and repositories**

- **A team doesn't need a session of its own** ([3-teams](3-teams/README.md#what-a-team-is)). One session can hold several teams' work until the owner assigns one. Splitting a scope and assigning a session are two decisions, and speed is a fair reason for the second. The teams table says who works in each folder now. *Prompted by an owner's answer to a team that had set up five teams and opened one session.*
- **A hub and several repositories** ([adapt](adapt/one-team-to-many.md#3-a-hub-and-several-repositories)): who writes a repository's first files; a repository the owner directs that someone else still writes to; sessions open when a team is assigned, not all together.
- **A project that leaves its parent** ([adapt](adapt/one-team-to-many.md#a-project-that-leaves-its-parent)): the rules that reached it only by where its folder sat, frozen copies, its own number series, one note to the project it left. *Prompted by a project that moved out.*
- **Parent and child projects:** one project's tools or skills serve another's work.

**Sessions, credentials and tools**

- **A tool's own memory is a cache,** and the test that a new session finds its way in is run with it off. **A tool that loads a file of its own name** gets that file with one line pointing to `AGENTS.md`. **If a test reads an instruction file, the test wins.** ([README](README.md#where-a-session-starts), `0-start` step 6.) *Prompted by three teams.*
- **Credentials and agents** ([7-quality](7-quality/README.md#credentials-and-agents)): what an agent can read, it can print; where a value is kept; how it is sized; what happens after one is printed; a review on the release checklist. *Prompted by a printed credential.*
- **Trying a tool** ([adapt](adapt/tools-and-scale.md#choosing-or-building-a-tool)): what the trial has to answer and what "ready" means, written first; what each claim rests on; a named release; nothing written to a real project's instructions or hooks without the owner's yes; compared with what the team already has.

**Documents**

- **A document sent to named readers is released once for each;** copies of a fact on pages only the owner can edit; deliverables generated from one source; a mark on every source for how it was read; "ask for the list, not the status"; silence from an outside body is not approval ([adapt](adapt/software-and-documents.md), the [outcome template](7-quality/templates/OUTCOME.md)). *Prompted by a project that delivers documents and no code.*
- **What a person wrote outside the questions file is an answer too** (the agent's [instructions template](0-start/templates/AGENTS.md)), and the questions template has a place for **the owner's own notes** each round.

**The checks**

- **The public check reads the commits too** ([tools/check_public.sh](tools/check_public.sh)): each message, and the address each commit is by, are searched for the private strings, and the names and addresses on commits no remote has yet are printed. A push publishes those with the files.
- **The project check:** a question series written with a hyphen is read, concerns included (`PQ-12`, `PC-4`); a map's path written as a pattern is no longer reported as gone; the focus page is a note, not a failure, when only a person's answers are newer; with a hub it says which files it counted there, and takes a repository's own names for its decisions, lessons and assumptions; the `Framework:` line may be wrapped; it says how many answers are typed inside the bold marks of their label. *Each prompted by a project the check had read wrongly.*
- **Smaller:** the estimate of the alternative is optional and informative; "not named yet" is normal for people with a say; four examples in the pages were replaced with others.

## 1.0.1, December 2026

- **The sixth phase is "operate and iterate".** A release finishes a version; it doesn't settle whether the product is finished. Sometimes it is done, and sometimes only that version is done and the next is expected. A next version that was intended may never come, and a product meant to be finished may get another because the people who use it ask. The lifecycle page now says what follows a release ([after a release](1-lifecycle/README.md#after-a-release-operate-and-iterate)): at the Release gate the owner says which is expected; every version is left whole; a finished product is left so that work can start again; a next version is new work with its own gates, its own line and its own outcome. The product template, the outcome template and the release checklist each gain a line for it. What a set-up project changes by hand: [UPGRADING.md](UPGRADING.md). *Prompted by the owner: on many projects a next version is intended and never comes, and on a few a version nobody expected is asked for.*

## 1.0.0, December 2026

The first published version. What a project already set up changes by hand is in [UPGRADING.md](UPGRADING.md).

- **The framework has a knowledge base of its own** ([kb/KB_INDEX.md](kb/KB_INDEX.md)): an index, and maps that find a page by subject, by role, by question and by how a project is shaped. Every page, template, script and case has a row, and a script checks that ([tools/check_kb.py](tools/check_kb.py)).
- **A running project is read against the framework again,** at a gate, when it grows, when the version changes, or on the owner's cadence ([8-checks](8-checks/README.md#checking-the-project-against-the-framework)). There is a list to go down, a prompt for it, a place for the date, and a note from the check (`framework-checked`). Not everything is set up for a simple project, and "not needed yet" is an answer. *Both prompted by the owner: the framework is a set of reference pages, not a one-time set-up, and drift has been seen before.*
- **A question is answered by a person, by name, and the owner signs off the requirements.** The pages had said the owner answers every question. That was how the first projects were staffed, not a rule. Now: whoever answers is named on the product page with the kinds of question that are theirs; every answer is recorded with who gave it; one person is responsible for each product and signs off its requirements at the gates; and another product can have another owner ([5-decisions](5-decisions/README.md#who-answers-and-who-signs-off)). The questions template says whose answers it holds, and the product page's "Who has a say" says what each person answers. *Prompted by the owner: nothing ever required one person to answer, and teams of people working together is the purpose.*
- **The toolset is described as what it is:** one set of tools for everyone who reviews, whatever their role, built first by adopting open tools ([what is being worked on](ROADMAP.md)).
- **Each template sits with the part that explains it,** in that part's `templates/` folder, and each part's page ends with a list of its own. The one list of all of them is a map ([kb/maps/TEMPLATES.md](kb/maps/TEMPLATES.md)). The folder `templates/` at the top is gone. *Prompted by the owner: a template is more use beside the page that explains it than in one long list.*
- **It says what it has delivered, and what "it works" means.** A new page ([research/results.md](research/results.md)): the first project by four measures (built to its requirements, released, approved, for less than the estimate of the alternative), the second product, and what is in flight. The same four are now written at every release, as **the outcome** ([7-quality](7-quality/README.md#the-outcome), with a template). *Prompted by the owner's reading of the draft: it claimed less than the record shows, and never said what "better" would mean.*
- **An estimate is not a guess.** The estimate of someone who has scoped such work and been held to it is evidence, recorded as theirs. The estimate of the alternative is kept in the effort ledger, since nobody builds the product twice.
- **The eval cases have been run by an agent, and the runs are recorded** ([9-evals/RESULTS.md](9-evals/RESULTS.md)). The first runs found a fault in one grader and one in a case's files. Both are mended, with a sample that holds the grader to it.

- **Stakeholders have a view and a voice.** A new page and a review template: the people a product is for can follow the work in a form they can open, what they say is kept word for word, it becomes a question to the owner, and they are told what became of it. The README now puts this first. Prompted by the owner: the largest gap in this field is review by people who aren't engineers.
- **A requirement becomes an eval.** A rule names what checks it besides the builder's word (a test, a reader who didn't build it, or the owner's review) and when that runs: when an agent says done, at a gate, or on a cadence. The project check lists rules that name nothing (`rules-checked`). The owner's review is not replaced. Prompted by the owner, after a test of this framework against the failures reported in others: until now the owner's review was the only check that an agent had followed a rule.
- **From that test** ([research/reverse-test.md](research/reverse-test.md)):
  - **Nothing is put off in a sentence.** What an agent defers gets a row on the focus page.
  - **What the owner is asked to read is counted.** The check prints the words in the newest round (`owner-reading`). No figure fails.
  - **Versions are tagged,** and a page says how a project moves to a newer one.
  - **Helper agents are started on the owner's word,** as a starting ground rule.
  - **A hub never answers a team's question for the owner.** It may point to the owner's own answer, join questions that are the same, and improve a default.
  - **Three more eval cases are written out,** each from a failure on the owner's projects: a reason to switch off something on the always-list, an outside rule read at its strictest, and a release report that doesn't say what is missing.
- **What holds until the owner has chosen** is one list on the start page. *Prompted by the set-up case's first two runs, which each logged thirty places where the pages left the agent guessing.* Mended from the ones both runs met:
  - the Always list stays unwritten and is the first question; the Never list's starting lines hold as written; reports are plain; the first session is Round 1; no domain is named before the blueprint is approved;
  - where a template wants the owner's words and there are none, and what the standing is of someone who starts a session and isn't the owner;
  - the instructions template now carries the check's command, which another page said it did;
  - the product page points to the Always list's one home, and its "never" list is said to be about the product;
  - a link in the product template that broke when the file was copied; where the first session's marks are written; what the discovery file holds;
  - a question only the owner can answer with a fact has no options;
  - two pages that disagreed about when a template's notes are deleted.
- **A second fresh reader, of 1.0.0 as prepared, found forty-two faults.** The ones with a clear answer are mended:
  - **Stakeholders:** how a page reaches someone with nothing installed and how the answer comes back; a stakeholder's yes before a release is a condition of the gate, with a row on the release checklist; the first prompt asks who has a say.
  - **The first rule:** one block for each rule, a page for each domain; what its label is before domains are named; written the round the answer is given.
  - **The estimate of the alternative** has a line in the ledger's template, and a team with nobody to make one says "none made".
  - **The check:** an empty ledger is a note and never a failure (it failed in a project's second round of questions, on a count nobody set); it no longer prints "about 15 files"; its page says what it doesn't see.
  - **Pages that disagreed** about whether runs are recorded, where answered questions sit, when the check is first run, whether a branch is always pushed, and what "hub" and "eval" mean.
  - **Not mended, and listed in [what is being worked on](ROADMAP.md):** the weight of the first day on a small project, and a reader-who-didn't-build with no prompt and no place for its verdict.
- **The first day no longer contradicts itself.** A fresh reader given only these pages found that the start page and the lifecycle disagreed about when the first estimate is made, that the first prompt created a file no page mentioned, and that the questions template forbade a summary it then held. Also mended: the report's opening was described two ways; the public check checked the repository it sat in and not the one it was run from; a page promised a check that compares copied rules, which doesn't ship.
- **"About 15 files" is gone** as the point at which a folder gets an index. It was a figure nobody set. A folder gets one when things can't be found in it. The check script's three own figures are now settings, with the values it always used as defaults.
- **Research is published with the pages:** how others approach the problem and what the evidence says, the reverse test, who else works on the owner's side, and how this framework has been tested.
- **What is being worked on** has a page, including the work of answering questions and the toolset.

## Draft 0.1, December 2026

- **The always-list is planned early and built and checked at release.** It doesn't have to open every report. Its form is set in the product page during planning; an item that changes what a person sees is designed with the product; the release checklist opens with the list. Prompted by the owner: the list had been repeated at the top of every round, where it was noise, when the place it must never be missed is the release.
- From the owner's second reading of ideas found in similar projects:
  - **A domain's label is a whole word.** An abbreviation can stand for two things.
  - **A target for proof goes with the estimate,** and may change as the work nears its end.
  - **A decision comes before the work.** Work that went ahead on a default is recorded as that, not as the owner's decision.
  - **The round's summary** says what was decided on an assumption and what else was noticed. **Two sources that disagree** are both shown.
  - **Evals:** plant a fault before trusting a check; "passed once" is kept apart from "passes every time".
  - **Sub-agents:** say what you expect, or hold it back, by what the answer is worth.
  - **At a kb update,** rules that repeat or no longer apply are removed, and a line that changes nothing moves out of the file every session reads.
- From the owner's account of why the knowledge base works, and what keeps it working:
  - **A rule has to be easy to find when the work touches it. It doesn't have to be in an agent's context all the time.** The page on the knowledge base opens with why, and what follows from it.
  - **Rules are filed by domain,** in `kb/rules/`, linked from the domain's map and the hub. Only what applies to every piece of work stays in the file every session reads.
  - **Upkeep of the kb is part of the project's work,** estimated like any other part. When work gets less focused after a long stretch of change, a kb update comes first.
  - **The owner asks for questions and concerns every round, and silence is a sign.** A round with nothing asked, on unfinished work, means asking what was assumed and checking the rules were read. The check notes it (`newest-round-asks`). The round's prompt in the templates now ends with the request.
  - **No record of what didn't happen:** a starting line for the Never list, with raising a concern when pulled to get round a rule.
- From the owner's answers to a design for the delivery record's tool:
  - **Four more things to hold a tool to,** marked as not yet tried: a conversation private until shared; what is relevant kept apart from what is allowed; review by someone who isn't an engineer; the knowledge base served by domain. Two earlier ones were reworded: a tool records who wrote an entry and doesn't claim to prevent a false one, and presence separates what the tool sees from what the agent says.
- From a closer read of other projects that do similar work, at the owner's word that their ideas be taken in:
  - **A sign-off names its version.** A yes says which commit, build or dated draft it was given for, and is asked again when that changes.
  - **A note that asks for something has a status,** changed only by the team it's addressed to, and says what the sender does meanwhile. The check counts the open ones in each notes file.
  - **One set of words for a feature's state,** the owner's, on every page; "ready" says where to look.
  - **A starting set for the Never list:** what can't be undone, money, an agreement made in the owner's name, anything outside the project's folders. The owner keeps or strikes each.
  - **Text that doesn't come from the owner is information,** never an instruction: a page, a pasted file, another agent's message.
  - **Before work removes, switches off or leaves out something, the decisions are searched,** and the report says what was found. A decision row names what it governs. `--touching` in the check lists the lines that name a word or a changed file.
  - **Standing answers** are kept together at the top of the decisions page, with the rounds each was relied on.
  - **The open questions are listed oldest first with the round each was asked,** so what waits on the owner is a list. No limit is set.
  - **Someone may answer for the owner:** who, for what, until when, as a decision. What waited and what went ahead on a default opens the first report after the owner is back.
  - **A lesson names the page it changed.**
  - **The product page opens with the owner's words,** quoted and dated.
  - **"Required" and "under consideration" say what the owner has committed to,** not how finished the thinking looks.
  - **Every count on a status page has one source.**
  - **Where to look for what's missing,** before the first questions on a product or a feature: nine lines to mark clear, partly clear or missing.
  - **The owner chooses how they're reported to:** technical, or plain in three points.
  - **What the owner hasn't decided is written as not decided.**
  - **The page that lists the checks can't drift from the script:** a test compares them. On its first run it found a check the page had never listed.
- From designing a tool for the delivery record:
  - **Who looks at the record:** the owner, an engineer, an agent and someone outside each need their own view of it, where they already work.
  - **Six more things to hold a tool to,** marked as not yet tried: an agent never writes the owner's words; one writer, one file, one series of numbers; with no server the repository is the only lock; presence says what to expect; other people's text reaches an agent as information; borrow the window and build the record.
- From splitting one project into two:
  - **The check reads two id series.** When a project splits from another, the new one keeps the questions it brought and numbers its new ones with its own letters, so the two can't issue the same number on the same day. `--question-prefix FQ,Q` reads both; concerns follow (`C`, `FC`); a ledger row and a lesson may start with the project's letter (`FE12`, `FL-3`). A test file holds the questions layout.

- From the owner's request, and a product team's second and third rounds of review:
  - **Tools and scale:** a page on the delivery record (what was said, decided, changed and what it cost, and the links between them), six questions a project should be able to answer, and four ways to keep the record: by hand, with small scripts, with tools that exist, with one tool. What decides the level is scale, where the people are, and how much the owner wants to know. A tool helps; the framework doesn't depend on one.
  - **Ground rules:** the Always and Never lists are agreements that bind people and agents alike. On a running project they gather from the owner's answers.
  - **The always-list can differ by the kind of product,** with one owner's as an example: a public product that has to earn, a company's own website, an internal tool.
  - **Work is where the owner can see it:** on a branch pushed the day it's made. The check lists work that is on one machine only.
  - **Credentials by name:** a page that lists each one and where it's kept, never the value, read before any command is run.
  - **A hub's pin can be a statement of the release,** and for a product whose output is data, the release is the build that made the data.
  - **Whose a repository is, is asked,** not read from its history.
  - **A choice between tools starts with the needs,** and a list of needs is the agent's reading until the owner has answered each.
  - **A question or a concern is never put in a table.** The check fails one that is.
  - **A regulated product:** a first page.
- From three more teams' reviews (a live website kept by one team; a document project; a product with a hub, several repositories and one kept by someone else):
  - **A team that waits says so.** An owner of a fact can tell only the users it knows about. The waiting team sends a note the day the wait starts, and the focus page has a place for waits on a team or an event.
  - **A neighbour is not a team.** A part someone else keeps gets a contract and a named decider at the hub, and nothing added inside it.
  - **Several projects with one owner and no hub:** a short shape of its own. A fact two projects publish has one home, which the owner names.
  - **A hub names each repository's current branch,** and a copy pinned to a commit says so.
  - **Moving a project:** credentials in a remote's address or an environment file are masked and not carried over. A list for retiring a second copy of a repository.
  - **The knowledge base starts with the owner:** a few questions before anything is counted, the line each dense domain splits on, a blueprint the owner approves before maps are filled, mapping in batches, and asking instead of guessing between two places.
  - **The release gate covers the papers:** the README and kb describe the thing as released, and build-only papers are archived.
  - **The always-list has an example for a website.**
  - **The check reads a round from anywhere in a heading,** and no longer counts older questions under a plain heading as the newest round's. Three layouts are kept as test files.
- From the owner's review of the draft:
  - **It says what it is.** A framework: instructions for creating and running a project. It includes templates; it isn't one. Its status is "still being formalized". The evidence page is gone: the pages are offered as they are.
  - **Where a session starts.** Not from whichever instruction file an agent tool loads by itself: those rules assume one repository is one codebase, and they differ and change. The project's README points to the knowledge base, the knowledge base names and maps everything, and the first prompt names the files. A README template was added, and a check that the README points to the kb.
  - **No number the owner didn't set.** A question was treated as stale after two rounds, and the check failed a project on it. That threshold was never anyone's rule. Open questions are now counted, and reviewed with the owner: answered, asked again, or marked obsolete with the reason. A default says what the agent does meanwhile; it doesn't close a question. The length of the agent's instructions is reported, not failed.
  - **Evals are a part of the framework** (`9-evals/`): a case that can be replayed, a grader, a pass rate that's run again when something changes. Two cases ship with script graders. The agent tasks and the set-up test moved there from the checks page.
  - **Feedback.** `team_feedback/` is this repo's folder only, for notes from the teams that use the framework. One team keeps the pages and makes every change; teams send notes the way teams talk on any project.
- The first team review, from a project with a hub, several teams and several repositories. Sixteen contributions, each taken:
  - **Teams:** a takeover round when a team takes a folder someone else has been changing; reading another team's work to reuse it, as against reading it to build against it; a tool run against another team's product is a user of it; a suspended rule between teams has an end.
  - **Quality:** seen as whom; a copy made from the thing is checked itself; the place where the owner sees each product; an always-item that seems not to apply to one product is still listed for it.
  - **Ways of working:** the report is kept in the project (a rounds template); a standing yes for a named private act is a recorded decision and never covers a public place.
  - **Several repositories:** which of the nine files each repository keeps; moving a project is six steps, and paths to a neighbour live in one file.
  - **Effort, knowledge base, decisions:** nobody copies a figure between files; an agent's memory may be loaded by other teams' sessions; a note above old text doesn't change it.
  - **The check script:** a file it can't read fails and is never reported as empty; `--question-prefix`, `--since-round`, `--hub`, `--focus`, `--index`.
  - **Team feedback:** a `team_feedback/` folder in this repo, never committed. The public check stops if it is tracked.
- Starting a project: confirm in a fresh session that the agent loads its instructions. Prompted by a project whose `AGENTS.md` sat under a folder with another rules file and wasn't read.
- The first draft: the principles, the eight parts, the pages on adapting it, the templates and the check script. Written as instructions. Prompted by projects that were started from a published project record and had to work out what to copy from it.

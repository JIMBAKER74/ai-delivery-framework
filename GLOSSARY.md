# Glossary

| Term | What it means here | Page |
|---|---|---|
| **Owner** | The person responsible for a product, who signs off its requirements and passes its gates. One for each product; another team's product can have another. The owner answers questions, or says who does | [5-decisions](5-decisions/README.md#who-answers-and-who-signs-off) |
| **Stakeholder** | Anyone with a say in the product: someone whose need it has to meet, whose yes it needs, or who answers questions about it. Named on the product page with their role and what is theirs to answer. The owner is one | [stakeholders](stakeholders/README.md) |
| **Agent** | An AI system that reads and writes the project's files and does the work | [2-ways-of-working](2-ways-of-working/README.md) |
| **Session** | One conversation with an agent. It ends, and what it knew that isn't in a file ends with it | [3-teams](3-teams/README.md) |
| **Round** | One cycle of read, work, ask, record and report, started by the owner | [2-ways-of-working](2-ways-of-working/README.md) |
| **Team** | A standing scope, its folder and its files. Not a conversation | [3-teams](3-teams/README.md) |
| **Hub** | The team that owns what the other teams share: the index, the product page, the release gate. Also the kb's index file, `kb/KB_INDEX.md`, which that team keeps | [3-teams](3-teams/README.md) |
| **Sub-agent** | A helper a session starts for one task. It sees only its brief | [3-teams](3-teams/README.md) |
| **Contract** | The written interface between two teams that build against each other | [3-teams](3-teams/README.md) |
| **Product** | Something that ships or is published on its own. The unit for phases and estimates | [1-lifecycle](1-lifecycle/README.md) |
| **Phase, gate** | Where a product is in its lifecycle, and what must be true for the owner to move it on. The sixth and last phase, operate and iterate, is sustaining a released version and saying whether a next one is expected | [1-lifecycle](1-lifecycle/README.md) |
| **Required / under consideration** | Whether a piece of work is committed or can still be cut without ceremony | [6-effort](6-effort/README.md) |
| **Knowledge base (kb)** | The files that say what is true now and where things are | [4-knowledge-base](4-knowledge-base/README.md) |
| **Domain** | A body of content with one owner. The unit a map covers | [4-knowledge-base](4-knowledge-base/README.md) |
| **Reading a project against the framework** | Going down the list of what a project has, part by part, to see what is kept, what drifted and what is now needed. Done at a gate, as the project grows, or on the owner's cadence | [8-checks](8-checks/README.md#checking-the-project-against-the-framework) |
| **Map** | A table of where things are in one domain | [4-knowledge-base](4-knowledge-base/README.md) |
| **Index ID** | A short name for a place in the kb, such as `DATA.P2`, used to point across domains | [4-knowledge-base](4-knowledge-base/README.md) |
| **One home** | A file or fact lives in one place, with the team that changes it. Others link to it | [4-knowledge-base](4-knowledge-base/README.md) |
| **Focus page** | The one page that says what matters now and what waits on the owner | [4-knowledge-base](4-knowledge-base/README.md) |
| **Question** | Something only a person can decide, written with a recommendation and a default, and answered by a person who is named | [5-decisions](5-decisions/README.md) |
| **Default** | What the agent does meanwhile if nobody answers. The question stays open | [5-decisions](5-decisions/README.md) |
| **Concern** | A risk, with what would happen, what would be done, and by when | [5-decisions](5-decisions/README.md) |
| **Decision** | An answer that outlasts the round, recorded with the words of the person who gave it, and who that was | [5-decisions](5-decisions/README.md) |
| **Rule** | A numbered statement of how the product must behave, quoting the person whose answer made it one | [5-decisions](5-decisions/README.md) |
| **Assumption** | What the agent supplied when a requirement left a gap, logged when it's made | [5-decisions](5-decisions/README.md) |
| **Lesson** | A mistake worth remembering, with the rule it left and the next case it should change | [5-decisions](5-decisions/README.md) |
| **Ground rules** | What the owner and the agents have agreed to hold to: the Always and Never lists. They bind people and agents alike, and they are the owner's | [0-start](0-start/README.md) |
| **Always-list** | The owner's short list of what the product must always have. No agent removes an item | [7-quality](7-quality/README.md) |
| **Done means seen** | A thing is done when it was seen working in its delivered form, and the report says where | [7-quality](7-quality/README.md) |
| **Fact / guesswork** | What happened to this project, against a reading, an article, or what the model believes | [7-quality](7-quality/README.md) |
| **Points** | Units of effort on the project's own relative scale. Never hours or days | [6-effort](6-effort/README.md) |
| **Ledger** | The table of estimates and actuals, by product and feature | [6-effort](6-effort/README.md) |
| **Unplanned share** | The part of delivered points that was in no estimate | [6-effort](6-effort/README.md) |
| **Delivery record** | What was said, what was decided and required, what was changed and what it cost, with the links between them. Files, scripts or a tool can keep it | [adapt](adapt/tools-and-scale.md) |
| **Neighbour** | A part of the product that someone else keeps. It gets a contract and a named decider, and nothing added inside it | [3-teams](3-teams/README.md) |
| **File check** | A script that reads the project's files and says whether they're being kept | [8-checks](8-checks/README.md) |
| **Outcome** | A few lines written at a release: built to its requirements, released, approved, and what it took beside the estimate of the alternative | [7-quality](7-quality/README.md#the-outcome) |
| **Eval** | A situation put to the agent that can be replayed, a grader for what it writes, and a pass rate that's run again when something changes. "A requirement becomes an eval" is wider: a rule names what checks it, which may be such a case, a reader who didn't build the work, or the owner's review | [9-evals](9-evals/README.md) |
| **Case, grader, run** | The three parts of an eval: the situation and its files; the script or rubric that marks the answer; one attempt, recorded | [9-evals](9-evals/README.md) |
| **Framework** | A set of instructions for creating and running a project: its decisions, communications, file structure and what each piece is for. This repo | [README](README.md) |
| **Template** | A file to copy, holding its shape and nothing else. The framework includes some; it isn't one | [templates](kb/maps/TEMPLATES.md) |
| **Project record** | One project's account of how it was run and what happened, such as a published spec. Not instructions | [README](README.md#status-and-known-gaps) |
| **Standing answer** | An answer of the owner's that settles a kind of question for good, kept at the top of the decisions page so it isn't asked again | [5-decisions](5-decisions/README.md) |
| **Reading** | What an agent takes the owner's words to mean. It is the agent's until the owner confirms it | [adapt/tools-and-scale](adapt/tools-and-scale.md) |
| **Evaluation before adopting** (preparation) | What "adopt the framework" starts with: finding out what is there, what adopting would change and cost, and where it would help, in a folder of its own that changes nothing else. The owner's answer may be yes, part, later or no | [0-start: evaluate before adopting](0-start/preparing.md) |
| **Overcome by events (OBE)** | A document or a requirement that was true when written and has been overtaken by a named event. Kept, not followed | [0-start: evaluate before adopting](0-start/preparing.md) |
| **Founding document** | An old document, untouched, that is still the source of a goal, a rule or a decision | [0-start: evaluate before adopting](0-start/preparing.md) |
| **Parent and child projects** | Two projects where one's tools, skills or data recipes serve the other's work. Each keeps its own kb and owner; a contract covers what crosses | [adapt: one team to many](adapt/one-team-to-many.md) |
| **Sustainment** | What operating a released product is: maintenance, updates and faults, done in rounds. A released product is never static, whether or not another version follows | [1-lifecycle](1-lifecycle/README.md#after-a-release-operate-and-iterate) |

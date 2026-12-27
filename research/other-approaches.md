# How others approach it

*December 2026. See [how to read this](README.md#how-to-read-it).*

## In short

1. **Most projects in this field are built by engineers for engineers, and put an engineer at the gate.** The person's part is to approve: a specification, a plan, a change to the code.
2. **They work on real problems,** and their own tests suggest the agent tools are taking over part of what they add.
3. **Few publish a product delivered with them.** Of seven we looked at, two publish named products in production, set against the team's own estimate of the alternative. Five name none on the pages we read. None says it was written from a product it had delivered. This one was ([what it has delivered](results.md)).
4. **The measured gap that few are aimed at is an agent knowing when to ask,** and what happens to the answer afterwards.
5. **This framework starts from the other end:** the owner decides the product, in their own words, and the people the product is for can see the work and be heard. It leaves the engineering method to the agent tool and the team, on purpose.
6. **Several of them do things this one doesn't,** and the list is below.

## Five perspectives

### 1. The specification comes first

*Examples: [Spec Kit](https://github.com/github/spec-kit), [OpenSpec](https://github.com/Fission-AI/OpenSpec), [AI-DLC Workflows](https://github.com/awslabs/aidlc-workflows), and the specification mode of at least one agent tool.*

- **The idea.** Write what is wanted as a specification, turn it into a plan and then into tasks, and have the agent build from those. The documents are the source of truth.
- **Where the person is.** At the start, answering a few clarifying questions, and at each step, approving a document.
- **What it gives.** A written trail from intent to code, and a place to catch a wrong direction before it is built.
- **What its users report.** A lot of text to review; documents that drift from the code; and the agent writing the document that later agents treat as the truth.
- **What we take.** A requirement should be traceable to the person who needed it. One of these projects logs each question it asks with the options shown and who approved, which is close to our questions file.

### 2. A team of roles

*Example: the [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD).*

- **The idea.** Agents play an analyst, a product manager, an architect, a developer and a reviewer, and hand documents to each other, as a human team would.
- **Where the person is.** Directing the roles, and approving what passes between them.
- **What it gives.** A full path from an idea to stories, with engineering practice built in.
- **What its users report.** Requirements written early that didn't reach the agent that built; items put off by a review and not read again; agents skipping steps.
- **What we take.** The names of things that go wrong between planning and building. Several of our own gaps were found by reading theirs ([reverse test](reverse-test.md)).

### 3. Discipline for the coding agent

*Examples: [Superpowers](https://github.com/obra/superpowers), [Agent OS](https://github.com/buildermethods/agent-os).*

- **The idea.** Give the agent habits: plan before coding, write the test first, review before saying done, follow the codebase's standards.
- **Where the person is.** Mostly out of the loop while the agent works, and reviewing at the end.
- **What it gives.** Better engineering behaviour from the agent, and in one case a practice we admire: it tests its own instruction text and publishes the result, including when a change made things worse.
- **What its users report.** Cost in tokens; and questions that ask what the request had already said.
- **What we take.** Testing the instructions. This framework has cases, graders and its first recorded runs ([tests](tests.md)). Theirs is the longer habit.

### 4. A record of what the agent did

*Examples: tools that tie an agent's session to the commit it produced, issue trackers kept as files in the repository, and logs of decisions.*

- **The idea.** Keep what the agent was asked and what it did beside the code, so that a change can be traced to the conversation behind it.
- **Where the person is.** Reading the record afterwards.
- **What it gives.** An answer to "why is this line here?"
- **What it leaves.** It records the session. It doesn't say who decided, or keep the owner's words apart from the agent's account of them.
- **What we take.** The record should be plain files that travel with the work. What lasts on a project belongs to the owner, not to the tool.

### 5. A place to review

*Examples: [Plannotator](https://github.com/backnotprop/plannotator), [Backlog.md](https://github.com/MrLesk/Backlog.md), [Proof's kit](https://github.com/EveryInc/proof-sdk).*

- **The idea.** A page where a person reads what the agent wrote, comments on a passage, and sends the comment back; or an inbox where the agent's questions wait without stopping the work.
- **Where the person is.** Beside the agent, during the work.
- **What it gives.** Working software, today, for things this framework does with plain files.
- **What it leaves.** They are built for developers, and none we read records who decided.
- **What we take.** Much. The [stakeholders page](../stakeholders/README.md) says what plain files can't do; these tools already do part of it. See [who else](who-else.md).

## What they have in common

- **The person approves.** Approval is the human's job in nearly all of them. Deciding the product while the work is under way, by someone who isn't an engineer, is not.
- **Questions are asked at the start,** of whoever is in the conversation, and the answer is kept in the agent's wording.
- **One person is assumed:** a developer who is also the product's owner. For that person these tools fit. The gap appears when the one who knows what the product must be is someone else.
- **Requirements are treated as fuzzy, and the fix as a better document.** One launch post puts the problem as "Requirements are fuzzy and you can't tell if the application meets them" ([post](https://kiro.dev/blog/introducing-kiro/)). We read it differently. To an owner with a clear picture of the product, the requirements aren't fuzzy. They are fuzzy to the listener, and the owner may lack the listener's vocabulary to say them precisely. No agent turns an unclear requirement into a better product unless the process clears it up, and that takes rounds, because both sides are learning, not only defining. A tool that sharpens the document without the person who holds the requirement in the room sharpens the listener's guess.

## What the evidence says

*Read at the source unless marked.*

- **The agent tools are taking over planning.**
  - One of these projects removed most of its planning and orchestration in January 2026. Its changelog says the tools' own planning mode and task lists now do that work ([changelog](https://raw.githubusercontent.com/buildermethods/agent-os/main/CHANGELOG.md)).
  - Another removed its automatic review of plans after its own trials found the loop roughly doubled the time and didn't measurably improve the plan ([release notes](https://raw.githubusercontent.com/obra/superpowers/main/RELEASE-NOTES.md)).
  - A third ran one comparison in which the agent tool's built-in planning passed slightly more checks than the framework, at about twice the cost, and an arm with no planning at all failed to build ([test](https://github.com/Fission-AI/OpenSpec/pull/2321)). One run each: a sign, not a finding.
- **Planning still matters.** That third arm is the evidence. What is being absorbed is the scaffold around planning.
- **What an agent is made to read costs.** A study of repository instruction files found they didn't generally raise task success and raised cost by about a fifth ([paper](https://arxiv.org/abs/2602.11988)). That applies to this framework's files too. It is why a rule here has to be easy to find when the work touches it, and doesn't have to be loaded all the time ([knowledge base](../4-knowledge-base/README.md)).
- **Agents don't reliably know when to ask.**
  - A benchmark found that models struggle to tell a well-specified instruction from an underspecified one, and do markedly better when they ask ([paper](https://arxiv.org/abs/2502.13069)).
  - A second found that leading coding agents recover only part of their full-information performance when a task hides a blocker ([paper](https://arxiv.org/abs/2604.09408)).
  - A third found that when an answer arrives matters: an answer about the goal lost nearly all its value after the first tenth of the work ([paper](https://arxiv.org/abs/2605.07937)). These used a simulated user on engineering tasks.
- **Who checks matters.** A study of a gated workflow found its weak point was an agent that runs and judges its own checks ([paper](https://arxiv.org/abs/2611.05094)).
- **Written specifications alone aren't shown to reduce defects.** A study of a large set of pull requests found no link. *Read from a summary only, and its sample used none of the tools above* ([paper](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84)).
- **Products delivered: two of seven publish them.** We looked at what seven of these projects say about products built with them, by the four measures on [what it has delivered](results.md): built to its requirements, released, approved, and for less than the estimate of the alternative.
  - **Kiro publishes case studies** of named products in production, each with the team's own estimate of the other way: one developer and eight weeks against fifteen engineers and one to two years; six engineers and 76 days against thirty engineers and twelve to eighteen months ([case studies](https://kiro.dev/case-studies/)). Requirements and approval are given in the vendor's and an executive's words.
  - **Posts about AI-DLC** name one internal system in production and two customers' comparisons of effort ([one of them](https://aws.amazon.com/blogs/publicsector/how-connectiverx-accelerated-innovation-with-ai-dlc/)).
  - **Spec Kit, OpenSpec, the BMAD Method, Superpowers and Agent OS** name no released product with its outcome on the pages we read: each one's README, site, launch post and the first page of its show-and-tell discussions. They give counts of users and stars.
  - **Those figures are the teams' own estimates,** published by the vendor. That is the same kind of evidence this framework gives: first-hand, from people who would know, and not checked by an outsider. It is how such work is judged, since nobody builds a product twice.
  - **Nobody independent has measured products shipped** with any of them, or with this one. The nearest are two benchmarks on tickets and test repositories, where nothing was released, and a comparison of six frameworks that describes them and measures no result ([paper](https://arxiv.org/abs/2606.04967)).
- **Where each came from, by its authors' account.** One calls itself an experiment. Two grew out of their authors' own working practice. Two were built on a company's internal practice. Two don't say. None says it was written down after delivering a named product with it. Three are built with themselves, which shows a tool being made, not a product delivered for someone else.

## Where this framework stands beside them

**What it does that we didn't find elsewhere, together:**

- It was written from products that had shipped, and it says what they were ([what it has delivered](results.md)).
- The owner's answers and decisions are kept word for word, apart from the agent's account of them.
- A question comes with a default, the work carries on, and the owner can overturn it later.
- What the agent assumed is logged beside the requirement it filled.
- What the product must always have is the owner's list, and no agent's reading of a rule removes an item.
- Effort is estimated and counted by product and feature.
- People who aren't the owner or an engineer are given a view and a voice.

**What others do that it doesn't:**

- **An engineering method.** How code is designed, tested, reviewed and branched is left to the agent tool and the team. That is on purpose: the gains we see are at the level of the product, the owner and the stakeholders. Where an agent is shown to plan badly, a planning method may be worth adding as a guardrail. That is open ([what is being worked on](../ROADMAP.md)).
- **Anything to install.** It is instructions and templates. Several of the others are working software.
- **A community.** It comes from one owner's projects, and its users so far are the teams on them.
- **Case studies from several companies.** One vendor has them. Ours are two products of one owner, with others in flight.
- **Test runs from outside.** Ours are our own, and few ([tests](tests.md)).

**What it costs that they complain of too:** the person's time. Here it is spent answering questions, not reviewing documents. It is still spent. See [what is being worked on](../ROADMAP.md).

## What was checked, and wasn't

- **Read at the source by the team:** the two changelog and release-note entries, the comparison test, the abstracts of the papers linked above, except the one marked, and the figures quoted from the case studies and the launch post.
- **What the seven publish about products delivered:** from an agent's reading of each project's README, site, launch post and first page of show-and-tell discussions in December 2026. Chat servers, videos and deeper documentation weren't read, so "none on the pages we read" means that and no more.
- **From the agents' reports, with a sample checked:** what each project's users report. Those lines say "users report", and the projects' own issue lists are the place to confirm them.
- **Not done:** nothing was installed or run. No project's maintainers were asked.

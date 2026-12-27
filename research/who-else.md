# Who else works on the owner's side

*December 2026. See [how to read this](README.md#how-to-read-it).*

## In short

1. **We found nobody doing the whole of it:** an owner who isn't an engineer deciding the product while agents build it, with the questions, the owner's words, the assumptions, the decisions and the effort kept together.
2. **The parts exist, as working software, for developers.**
3. **Other fields solved "the doer must not guess" long ago,** and four of their mechanisms look worth trying.

## The nearest work

*Stars and dates are the code host's figures on December 27, 2026, read by the team.*

- **[Plannotator](https://github.com/backnotprop/plannotator).** A local page for reading what an agent wrote, commenting on a passage and sending the comment back, with an inbox where agents' questions wait while the work goes on. About 17,800 stars in its first year. Built for developers.
- **[AI-DLC Workflows](https://github.com/awslabs/aidlc-workflows).** A workflow that asks with a recommended option and logs the question, the answer and who approved, as files in the repository. About 7,500 stars. Its guide says it records that a person acted and leaves their words out of what is committed. We read that as a privacy choice: pasted secrets end up in a repository. It is a caution for anything that keeps a person's words, this framework included.
- **[Backlog.md](https://github.com/MrLesk/Backlog.md).** Tasks as Markdown files in git, for people and agents. About 7,900 stars.
- **[Proof's kit](https://github.com/EveryInc/proof-sdk).** An editor for people and agents writing together that marks which wrote each passage.

Each does one part better than plain files do. None that we read is built for an owner who isn't an engineer, and none records who decided.

**Two things we didn't find anywhere:** effort counted by product and feature against an estimate, and a written default that the agent carries on with and the owner can overturn later. "Didn't find" means in a few days' search, in English. It isn't a claim about the field.

## Mechanisms from other fields

*From summaries of each field's practice, not from its primary texts. None has been tried in this framework. They are listed in [what is being worked on](../ROADMAP.md).*

1. **The back-brief.** In military practice a subordinate restates what is wanted, and why, before acting. In medicine a patient explains the plan back in their own words, and "do you understand?" doesn't count. A questions file catches the gaps an agent sees. This is the one mechanism we found that catches a misreading the agent doesn't know it made.
2. **A stop for goals, a default for details.** From the study of when an answer arrives ([paper](https://arxiv.org/abs/2605.07937)), and from open-source practice where silence counts as agreement except for a named class of decision.
3. **A list, agreed once, of the kinds of gap that may be filled without asking.** From clinical trials. Everything filled under the list is logged and signed off together.
4. **A needed-by date on a question, and "answered" kept apart from "closed".** From construction's request for information, where the one who asked decides when an answer is enough to build on. The same source is a warning: a long-established, formal practice still loses a share of its questions to silence.

## A caution for anything that asks people to review

A study of live group discussion with an AI facilitator found no gain in agreement, and found the facilitator shifting the outcome ([paper](https://arxiv.org/abs/2605.14097)). A person offered many things to approve tends to stop reading them. What a reviewer is asked has to stay small ([stakeholders](../stakeholders/README.md)).

## What was checked, and wasn't

- **Read at the source by the team:** the four repositories' figures and descriptions, and the abstracts of the two papers.
- **From an agent's report, not re-checked:** what each tool does in detail, and the other fields' practices.
- **Not done:** none of these tools was installed or run.

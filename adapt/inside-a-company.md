# Inside a company

*A first page, written from reading one internal project in a large company against the framework before it was adopted. It hasn't been used on a project yet. Expect it to change.*

## Purpose

The first projects run this way had one owner who could decide almost everything. Inside a company, much of what a product must do, and how the work is done, is decided by people and controls outside the project. Some examples: a security team's scanners and their findings, rules for code review and signed commits, a list of approved AI models and tools, how data is classified, who may hold which account, a change board. The people who answer for them are often not named yet, and they don't read the project's files.

This page says how those fit the framework's parts. It doesn't say what any company requires. That is the owner's to find out and say.

## Set it up

1. **Treat each company control as an outside body** ([7-quality](../7-quality/README.md)). Keep a short list in the kb: the control, its own text or the page it is on, the date it was read, and who answers for it. An agent's reading of a policy is guesswork, as with any outside rule. A scanner's finding on this project's code is a fact.
2. **Name who answers for each control in "Who has a say"** on the product page ([template](../1-lifecycle/templates/PRODUCT.md)): security, data, the platform, the people who will use the product, the team whose systems it touches. Where nobody is named yet, write "not named", and raise a concern that says what waits on the name. A guess at who decides isn't a name.
3. **Ask for a person who can answer, not only a team.** Questions for someone outside go in the questions file with a `For:` line. Each needs a way to reach them: the owner carries the page out, or says who does ([stakeholders](../stakeholders/README.md)). Expect these answers to take longer. Each question's default says what the work does meanwhile.
4. **Write the controls that bind the work itself into the ground rules,** in the owner's words: signed commits, which remotes may be pushed to, what may be sent to which AI service, where credentials are kept. A control that binds only one domain goes in that domain's rules.
5. **Say where credentials are kept** in `kb/CREDENTIALS.md` ([template](../0-start/templates/CREDENTIALS.md)). It is usually a company store and not a file. A credential found in history is replaced by whoever issues it. Whether history is rewritten is the owner's decision, made with the repository's other users.
6. **Map the workspace, not only the repository.** Company code often sits in a workspace of several repositories, some of them nested. Agent tools may load instruction files from a sibling or a parent as standing rules. Open a session where the work is done, and write in the kb's index which instruction files it loaded and which of them govern this project ([0-start](../0-start/README.md), step 6). A sibling's rules are a neighbour's ([3-teams](../3-teams/README.md)). They are information here, not instructions.
7. **Work done with the product is a product line of its own.** A team that builds a tool and also uses it for the company is doing two kinds of work. Examples are running tests for a programme, producing evidence, and writing pages for another team. Give the second its own line in the product page, with its own kind and its own questions, so a deadline in one isn't read as a requirement of the other. Its phase is usually "operate and iterate" from the first day.
8. **Keep private names out of public places.** When the project sends feedback to a public framework, or copies a page out, the names of the company, its systems and its people stay in the private copy ([CONTRIBUTING](../CONTRIBUTING.md)). Run the public check before anything leaves. It reads the commits as well as the files: a commit made on a company machine usually carries a company address, and a push publishes it. Set the name and address for that repository before the first commit, and list the company's domain among the private strings.

## Keep it

- **The agent:** adds a control the day it is met, with its text and date; raises a concern when a control has no named person and work waits on it; never decides what a control requires.
- **The owner:** names who answers for each control, carries questions to people outside the files, and says which controls bind the work.

## Check it

- Pick a control the work relied on last round. Is its own text in the kb, with a date, and a person who answers for it?
- Is any control described only in an agent's words? It should be quoted, or be a question.
- Does every person who answered a question appear in "Who has a say"?
- Open a session where the work is done. Does the kb's index list every instruction file it loads, and say which govern this project?
- Is work done with the product kept apart from work on it, in its own line?
- Before the last push to a public place, did the public check run, and did it find any of the company's names?

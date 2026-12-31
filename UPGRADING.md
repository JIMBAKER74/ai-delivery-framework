# Moving a project to a newer version

Versions are tagged in this repository. A project says which one it follows in the `Framework:` line at the top of its `AGENTS.md`.

**Staying current is the project's choice.** Nothing requires a project to move to a newer version. A team takes one up when it has a reason: a page it needs, a fault it has met, a gate where the project is read against the framework anyway. New versions are in the [change log](CHANGELOG.md); a project meets them when it next reads itself against the framework.

**What a version may change.** Pages and templates. A project copied its templates and changed them, so nothing here reaches into a project and nothing is overwritten. This page lists, for each version, what a project that is already set up changes by hand.

**The rule this page keeps:** if a version makes the check fail on a project that passed the version before, it says so here, with what to change.

## 1.1.0, from 1.0.1

Nothing that passed the check before fails now. Three checks that failed wrongly now pass or are notes: a map's path written as a pattern, a focus page older only than a person's answers, and a wrapped `Framework:` line.

**A project that adopted without an evaluation** can do one looking back: what it took, what it gave, what the product delivered meanwhile, and whether to keep it all, keep part, or step back ([evaluate before adopting](0-start/preparing.md#a-project-that-already-adopted)). It is worth a round before moving up a version by the list below.

New pages: [evaluate before adopting](0-start/preparing.md); [taking over a project](adapt/taking-over-a-project.md); [inside a company](adapt/inside-a-company.md). New sections: [credentials and agents](7-quality/README.md#credentials-and-agents); [a project that leaves its parent](adapt/one-team-to-many.md#a-project-that-leaves-its-parent). A project already set up needs none of them unless one describes it.

**Change by hand, when it suits a round:**

1. **`AGENTS.md`, the `Framework:` line:** the version becomes `1.1.0`.
2. **`AGENTS.md`, "Before you do anything", step 3:** add that the agent also looks at what changed in the project's folder since the last round's commit, because a person may have answered outside the questions file.
3. **`docs/PRODUCT.md`:** where a released product's line says "done", say "sustained as it is". Its upkeep is work like any other: estimated, and recorded in the ledger.
4. **If your tool keeps a memory of its own:** move anything a session on another machine would need into the project's files, and leave a pointer in the memory.
5. **If your tool loads a file of its own name and not `AGENTS.md`:** give it that file with one line pointing to `AGENTS.md`.
6. **Before your next push to a public place,** run the public check again. It now reads commit messages and the address each commit is by. Add to your private strings any address or domain that must not be published.
7. **If your questions are numbered with a hyphen** (`PQ-12`), name the series with it: `--question-prefix PQ-`.
8. **If you run the check with `--hub`:** read its new note, `start-files-at-hub`. It names files it counted at the hub that a repository opened alone needs for itself.
9. **Projects with several teams:** the teams table gains a column, "Who works there now".

## 1.0.1, from 1.0.0

Nothing that passed the check before fails now. The sixth phase has a fuller name, **operate and iterate**, and the lifecycle page says what follows a release ([after a release](1-lifecycle/README.md#after-a-release-operate-and-iterate)).

**Change by hand, when it suits a round:**

1. **`AGENTS.md`, the `Framework:` line:** the version becomes `1.0.1`.
2. **`docs/PRODUCT.md`:** where the phases are listed, the last becomes "operate and iterate". For each product that has been released, add to its line what is expected after this version: done, or a next version, with what is known of it. A next version already under way gets a line of its own, with its own phase.
3. **A released product's README and "not yet" list:** read them once. Does anything live, or anything the README says, lean on a version that hasn't started? If so, say what exists today.
4. **Your own outcome pages and release checklists** gain one line each if you want it: what comes after this version ([the outcome](7-quality/templates/OUTCOME.md), [the checklist](7-quality/templates/RELEASE_CHECKLIST.md)).

## 1.0.0, from Draft 0.1

Nothing that passed the check before fails now. One thing moved: **the templates.** Each now sits with the part that explains it, in that part's `templates/` folder, and the folder `templates/` at the top is gone. Your project's own copies are untouched. If a page of yours links to a template in the framework, [the list of every template](kb/maps/TEMPLATES.md) says where it is now.

**Change by hand, when it suits a round:**

1. **`AGENTS.md`, the `Framework:` line:** the version becomes `1.0.0`.
2. **`AGENTS.md`, your own copy:** add the lines the [template](0-start/templates/AGENTS.md) gained, if you want them. Each is yours to keep, change or strike:
   - under Never: no helper agents without the owner's word for that piece of work;
   - under Asking: what someone who isn't the owner says is quoted, and becomes a question to the owner;
   - under Working: nothing is put off in a sentence; and built work that is reported done says which rules it touched and what checked each.
3. **Each rule in `kb/rules/`:** its "Guarded by" line now names what checks the rule besides the builder's word, and a new line, "Checked when", says when that runs ([template](5-decisions/templates/RULE.md)). "None yet" is allowed and is listed by the check.
4. **`kb/FOCUS.md`:** add the "Put off" section from the [template](4-knowledge-base/templates/FOCUS.md).
5. **`docs/PRODUCT.md`:** add "Who has a say" from the [template](1-lifecycle/templates/PRODUCT.md), if anyone besides the owner does.
6. **A report about a release** opens with the always-list. Other reports don't have to. If your `AGENTS.md` says every report opens with it, that line is now yours to keep or change.
7. **`docs/PRODUCT.md`, "What it must always have":** the list's one home is `AGENTS.md`. If your product page keeps a second copy, replace it with a line that points there.
8. **`AGENTS.md`, "Before you report":** add the check's command, if it isn't there.
9. **`docs/EFFORT.md`:** add the line for the estimate of the alternative from the [template](6-effort/templates/EFFORT.md), if someone on the project can make one.
10. **At your next release,** write [the outcome](7-quality/templates/OUTCOME.md).
11. **`docs/QUESTIONS.md`:** add the line at its top that says whose answers the file holds ([template](5-decisions/templates/QUESTIONS.md)). An answer from anyone else starts with their name.
12. **`docs/PRODUCT.md`, "Who has a say":** each person is named, and the third column is now what is theirs to answer ([template](1-lifecycle/templates/PRODUCT.md)). If only the owner answers, one row says so.
13. **`AGENTS.md`, the `Framework:` line:** add when the project was last read against the framework ([8-checks](8-checks/README.md#checking-the-project-against-the-framework)). The check prints it as a note and never fails on it.
14. **`kb/DECISIONS.md` and your rules:** where an answer came from someone other than the owner, say who beside the quoted words. Nothing already written has to change.

**The check:**

- Two new lines appear, both notes that never fail: `owner-reading` and, if you have rules, `rules-checked`.
- Three figures inside the script are now options with the same values as before: `--stale-hours`, `--empty-start-lines`, `--lessons-checked`. Nothing changes unless you set one.
- `tools/check_public.sh` now checks the repository you run it from. Before, it checked the repository it sat in. Run it from inside the folder you are about to publish.

**New pages to read:** [what it has delivered](research/results.md), "What holds until the owner has chosen" in [0-start](0-start/README.md), [stakeholders](stakeholders/README.md), the second part of [9-evals](9-evals/README.md), [research](research/README.md), and [what is being worked on](ROADMAP.md).

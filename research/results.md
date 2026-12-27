# What it has delivered

*December 2026. Kept current with each version.*

## In short

**This framework was written from products that shipped.** Its first form ran a project that took two apps, a server and a website from the first commit to submission in three app stores in 46 days, with AI agents writing nearly all of the code. All six store listings are live. A second product built the same way has shipped since, and what that second use showed is what version 1 mends. Other projects are in flight, and they support the expectation that it carries.

Two similar products is a small set. It is not an empty one, and it is how this framework differs in origin from most: the products came first and the framework was written from them. The first project's record is public, with its failures in it, so a reader can hold this account against it. It is the owner's own record, and nobody outside has audited it.

## What "it works" means here

A framework can't promise a better product if "better" is a matter of taste. It can be held to four things, and so can any team that uses one:

1. **Built to its requirements.** The product does what its requirements said, as they were defined, and each was seen working by someone other than the agent that built it.
2. **Released.** It reached production: a store, a live site, a system in use.
3. **Approved.** The people it was for accepted it: the owner, the stakeholders, and any outside body that rules on it.
4. **For less than the alternative.** It took less time or money than the estimate of the other way of doing it.

On the fourth: a product is rarely built twice, so the comparison is an estimate. That is how work has always been chosen. Someone who has scoped and been held to such estimates says what each path would take, a path is picked, and afterwards it either met the expectation or didn't. An experienced owner's estimate is evidence. It is stated as theirs, with what it rests on. Work that takes as long with agents as it would have without them is not better, however it was built.

**"Exceeded" has a plain meaning too:** more of what was wanted shipped than the plan at the start said could.

## The first project, by those four

*The public record, with what was measured kept apart from what was estimated: [tws-ai-spec](https://github.com/JIMBAKER74/tws-ai-spec).*

| Measure | What happened |
|---|---|
| **Built to its requirements** | A messaging app for children with games in it, a companion app for parents, a server that connects the two, and a website. It exceeded its first set of requirements: at the start, the agent's own estimate was that the parents' app would have to wait a year and that only a few games could be added. The parents' app shipped with it, and so did eighteen games |
| **Released** | Submitted to Apple's, Google's and Amazon's stores 46 days after the first commit. All six store listings were live by December 7, 2026 |
| **Approved** | By its owner, who directed it in about 100,000 words of answers over 123 rounds, and by all three stores' reviews. By the owner's account, most of that direction was judgement about the product and the stores, not technical knowledge |
| **Against the alternative** | The owner has estimated mobile work for companies large and small. His estimate for the same work without agents: a team of about ten engineers taking about twice as long, not counting product management |

**Where it fell short, and what that became.** It shipped a few days later than planned. Requirements for validating purchases were added along the way. And agents drifted from requirements that didn't agree with their own view of what was sensible, until the owner's review caught it. Each of those is now a practice here: new scope is flagged the round it appears ([6-effort](../6-effort/README.md)); what a product must always have is the owner's list, and no agent's reading removes an item ([7-quality](../7-quality/README.md)); and the worst of those drifts are written out as cases an agent can be tested on ([9-evals](../9-evals/README.md)).

## The second product

A second app, built on the first one's library with the framework as it then stood, has shipped. Using the framework a second time is what showed where it was thin. Those gaps were found because there was a framework to hold the work against, and they are what version 1 closes ([changelog](../CHANGELOG.md)).

## In flight

Three more projects use it now: a phone and watch app, a game for a competition, and an operating-system prototype. They aren't finished, and what is claimed for them is this much: they support the expectation that the framework carries to work unlike the first, and their teams reviewed the draft of this version from their own use of it. Their notes changed it.

## What your team can show

If you use this framework, or any other, these are the things that let someone else judge the result. The framework asks for them at a release ([the outcome](../7-quality/README.md#the-outcome), [template](../7-quality/templates/OUTCOME.md)):

- **The requirements as they were written,** with which were met, which weren't, and where each was seen.
- **Where it is in production,** and since when.
- **Who approved it,** in their words, and which version.
- **The estimate of the alternative:** whose it is, what experience it rests on, and when it was made. Beside it, what the work took: the days, the people, the points and the tokens.

Send them, failures included ([CONTRIBUTING](../CONTRIBUTING.md)).

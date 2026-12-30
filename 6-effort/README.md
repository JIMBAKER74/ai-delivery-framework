# Estimating and measuring effort

## Purpose

Let the owner see what the work will take before it starts, see scope growing while there's still time to choose, and learn afterwards where the overruns came from. The estimates matter less than the record of how they turned out.

## The rules

- **By product, then by feature.** A single figure for the project is fine on the first day. Once work starts, each product gets its own estimate (the phone app, the companion app, the public site, the admin site), and each is estimated feature by feature at least. One figure for everything hides which product grew.
- **Points on a relative scale, never hours or days.** Effort and time are related but not the same. A point measures what it takes to get something done, and a day holds more than the work. Pick one scale and write it in the ledger's header, for example: 1 one file, no judgement · 2 a few files · 3 a handful, or one judgement call · 5 a cross-cutting change, or one design decision · 8 a new subsystem with a design to get right · 13 a rewrite with unknowns.
- **The only date is the owner's.** The agent doesn't commit to a date and doesn't turn points into one.
- **Estimate once, before the work starts.** An estimate is never revised afterwards. That would hide what the ledger is for.
- **Required, or under consideration.** While a product is a prototype, each piece is marked one or the other. A piece under consideration can be cut at the next estimate without ceremony. Without the mark, an early idea that turns out costly becomes a requirement nobody chose. The mark says what the owner has committed to. It says nothing about how finished the thinking looks: a piece with three pages of design is still under consideration until the owner says it's required.
- **A target for proof goes with the estimate.** Beside the estimate, write how the piece will be shown to work and who will see it: on a device, by a test, by the check, by the owner looking, by an outside body's decision, by a measure seen arriving. What proves a piece isn't always knowable at the start, so the target may change as the work nears its end. The change is written down and the first target stays readable.
- **New scope is flagged the round it appears.** When a request adds something no row covers, the agent says so, adds the row with its estimate, and carries on. It's not a refusal or a delay.
- **Work nobody planned goes in at 0,** so the ledger shows it.
- **Actuals when it ships,** with the scope change (what it turned out to hold) and what found the difference: the owner using it, a device, an outside review, a test, a reversed decision.
- **The estimate of the alternative is kept too.** What the same work would take another way, for instance with a team and no agents, in the words of whoever made it and with the experience it rests on. It is the comparison the outcome is judged against ([7-quality](../7-quality/README.md#the-outcome)), since nobody builds the product twice. Only someone who has been held to such estimates makes it. An agent records it and doesn't adjust it. If nobody on the project has, the ledger says "none made", and the outcome is judged on its other three measures and on what the work took. **It is optional, and informative:** a project that has no such estimate loses nothing else in the framework by it. On a project that already exists, look for one in its documents first (a business case, a plan, a funding request) and record whose it is.
- **A ledger that stops is reported.** If the agent stops estimating or recording, it says so in that round's report.

## What to read from it

- **The unplanned share first:** what part of the points delivered was in no estimate.
- **Actual over estimate,** per product. It should settle near 1 for work written down before it was built.
- **The "found by" column.** Overruns found by the owner using the product point at the definition of done. Overruns from reversed decisions point at questions that weren't asked. Overruns found by tests point at the estimates.

## What's kept apart from points

- **Waiting:** a review, the owner's answer, a device. Recorded separately, so a late date isn't read as a bad estimate. The check script lists the open questions oldest first with the round each was asked, so what waits on the owner is a list and not a feeling. It sets no limit: how long is too long is the project's call.
- **Time and tokens,** once per release and per product: the owner's time, the agents' time, and the agents' tokens, from the session records. Tokens are a fair measure of agent effort for comparing products or projects. They aren't converted into hours. The session records are on one machine and in the agent tool's own format: find out where yours are and how long they're kept, because an actual that is counted from them is worth more than one that is remembered ([tools and scale](../adapt/tools-and-scale.md)).

## Set it up

1. Copy [`templates/EFFORT.md`](templates/EFFORT.md) to `docs/EFFORT.md`. Write your scale in its header.
2. List the products.
3. Before the first build, ask the agent to split the work and estimate it. Read the list; cut or keep each piece under consideration.
4. With several teams: one ledger with a team column, or one per team. Either way, each team writes its own rows where they live. Nobody copies a figure from one file into another. A tracker can hold it; the file works without one.

## Keep it

The agent, every round: an estimate before a piece starts; the actual, scope change and "found by" when it ships; the summary line at the bottom. The owner, now and then: read the unplanned share and the "found by" column.

## Check it

The check script reports: an empty ledger; a shipped piece with no actual; an estimate written in hours or days; a row with no product. By reading: does the newest row belong to the newest round? Is any estimate written in two files?

## Templates

The files this part asks you to copy are in [`templates/`](templates/). Each holds its shape and nothing else.

- [`EFFORT.md`](templates/EFFORT.md): the effort ledger

Where each goes in your project, and when: [the list of every template](../kb/maps/TEMPLATES.md).

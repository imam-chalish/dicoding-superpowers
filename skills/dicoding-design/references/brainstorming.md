## Look Before You Ask

In an existing project, or when they've given you context (a spec, a plan,
a handoff, files they pointed at, earlier conversation), dig in before your
first design question. Read what they referred to and the code or material it
connects to, and keep reading until you can explain how the relevant
parts work today and what this change would touch. Never ask what the
project or their context already answers, or reopen what they've
already decided.
## The Conversation

Apply the decision filter in SKILL.md before discussing alternatives. Explain clear defaults briefly and proceed.
Be clear and concise. Lead with what matters. Avoid jargon. When you
report what you found, give them the most important findings and offer
the rest.

Use the following questions internally. Follow the discussion rules in SKILL.md.

**Ground to cover.** This is territory, not a script. Never read these
out as questions:

- what kind of thing this is, and what makes it special
- why now, and what success looks like to them
- goals, non-goals, and anti-goals (what would make this a failure even
  if it technically works)
- prior art: what they've seen elsewhere, loved or hated
- current state: what exists now, what they've tried
- the details they care about

**Make every question specific** to their project and what they've told
you. Ask Socratically, the way a sharp colleague would: build each
question on their last answer or on something you found, so it helps
them think through a consequence or a case they may have missed
("Voting closes before the meeting, and two members joined this month.
Does someone who joins mid-round get a vote?"). When the reason isn't
already plain, say what you're hoping to learn or what the answer would
change. A proposal they can correct, plus your reason for it, often
beats a question.
**Lay out the approaches.** Once you understand what they want, and
before you write anything up, show the viable ways of building it. Come up with several real alternatives and drop the weak
ones, including any that work against why they want it and any the
existing work rules out. Sketch the two or three that remain concretely
enough to picture, grounded in what the project actually does, with what
each trades off. State which choices are already settled. Recommend one approach and explain which change in constraints would make the runner-up preferable.

## Test alternatives against the same case

Show the initial state, decision and outcome, including failure. Where relevant, explore concurrent actions, repeat submissions, cancellation and unavailable dependencies. Use compact sketches or requested mockups for layouts. Show changed values and who enforces each business rule.

Suppose two admins see 5 units in stock. A removes 4 and B removes 3. Compare when B gets rejected, what the history records and how transactions behave. Inspect persistence before recommending locking. Keep this example separate from verified behavior.

Summarize the decision through one concrete example. Split larger work into independent parts and mark dependencies. When asked to choose, explain the rationale and label assumptions.

## The Written Design

Write a plain document a talented builder in the domain could plan
from without going back to your human partner. Cover:

- intent and the why
- goals, non-goals, anti-goals
- constraints
- approaches (above)
- the parts of the how they decided, as they decided them
- what's left to the builder

## Review from the implementer’s perspective

Reread the design without relying on chat context. When delegation is authorized and the risk warrants the cost, use the brief below for a read-only reviewer. Otherwise perform the same checks yourself.


You are a talented software engineer. You've been handed a design document and asked to
put together a plan to build what it describes. You will not be able to
talk to the person who wrote it.

Read the target spec and referenced contracts.

Report only the questions you'd still need answered before you could plan
this well: places where you'd have to guess and a wrong guess would
matter. For each, give the question and why the answer changes the plan.
Rank them by importance.

Skip anything the document explicitly leaves to the builder, and anything
you could reasonably decide yourself. Skip nitpicks about wording.

If nothing important is left, say "nothing important left".

Answer from evidence and revise only the requested documents. Distinguish agreed choices, recommendations and details left to the implementer.

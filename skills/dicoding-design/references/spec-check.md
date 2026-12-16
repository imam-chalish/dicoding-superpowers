# Turn discussion into a standalone spec

Follow The Written Design in [Superpowers](upstream/brainstorming.md). Scale detail to risk. Combine sections for small changes. For cross-layer features, make the following clear.

1. **Context and goals.** Identify the actor, current problem, reason for change and expected outcome.
2. **Scope.** Separate deferred work (non-goals) from outcomes the design must prevent (anti-goals).
3. **Rules and constraints.** Distinguish sourced facts, user decisions, recommendations, assumptions and unresolved issues.
4. **Alternatives.** For material decisions, record the problem, credible options, rationale, costs and conditions for reconsideration.
5. **Design.** Show rule ownership, data identity and relationships, inputs, lifecycle, persistence and failure behavior.
6. **Behavioral evidence.** Trace a successful example and the highest-risk failure to observable results. Identify how to verify them.
7. **Implementation discretion.** Separate details left to the implementer, open questions and decisions that require approval to revisit.

## Can readers trace the workflow from the spec alone?

Follow one example from creation through the next read. Combine similar cases and select relevant checks.

- **Initial state and changes.** Show minimum valid input, defaults and how updates treat missing values, nulls and empty lists.
- **Interacting rules.** Use a small matrix for interacting flags or permissions. Distinguish stored state from eligibility for display.
- **Shared decisions.** Trace one action from the displayed permission to the write. Could the UI or read handler independently reconstruct the rule from a count or status and still pass the example? If so, specify how it uses the domain decision. Show the outcome if eligibility changes after the page loads. Keep purely local UI behavior local.
- **Value sources.** Identify session, route, form and persisted values. Show who verifies ownership and how ordering works.
- **Cross-PR decisions.** Trace material plan decisions back to the spec. Flag gaps and inconsistencies across PRs.
- **Consistent examples.** Carry the same values through the workflow. Label illustrative fixtures and distinguish them from verified contracts.

## Independent review

For a larger spec use the [review prompt](upstream/builder-check-prompt.md) with a read-only reviewer when authorized and useful. Otherwise review without chat context. Group findings following the upstream process.

- Already answered by sources or discussion → incorporate the answer and reference.
- Minor detail or clear choice → decide and explain consequential assumptions.
- Requires the decision owner → record the impact and prioritize the question that unlocks the most work.

Resolve contradictions across diagrams, contracts and failure paths. Link related plans and note remaining discrepancies. Keep draft approval and implementation verification separate.

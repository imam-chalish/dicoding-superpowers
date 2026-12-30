# Focused independent review

Run after self-review of a substantial spec, roadmap or implementation plan. Use one fresh read-only reviewer per document. A spec and roadmap prepared together can share one reviewer with separate records. Use a clean context without author chat, scores or previous verdicts. Follow user and host permissions. Never impersonate the reviewer.

## Prepare

Use the absolute path to this skill's `scripts/focused_review.py` as `$helper`. Set `$stage` to `design`, `roadmap` or `plan` and `$doc` to the saved document.

```bash
python3 "$helper" prepare "$stage" "$doc"
```

Keep the digest and report path with the coordinator. Use two messages to the same reviewer. Respect blind exercise exclusions throughout.

1. **Before sharing the proposal**, send confirmed requirements, scope, constraints, base revision, applicable guidelines and relevant prior human decisions. Separate settled business requirements from suggested implementations. Ask the reviewer to inspect only the base and its tests (for example via `git show <base>:<path>` and `git grep` at that revision). Withhold the draft, solution hints, current diff and earlier verdicts. Wait for a short independent approach identifying owners, the simplest safe sequence and a comparable caller or test for each material decision. If no precedent fits, explain the closest mismatch. If the reviewer already saw the proposal, use fresh context or disclose the limitation.
2. **Compare with the proposal.** Now send the document, digest, relevant upstream plans and supporting sources. Ask the reviewer to verify and return the digest. For each consequential deviation, cite the precedent and a concrete constraint or failure that explains why it does or does not fit. Compare safety, readability and change cost. Trace one plausible requirement change to the files that would need edits. Use that exercise to expose misplaced responsibilities without implementing hypothetical features. Keep justified differences and challenge unsupported complexity.

## Reviewer assignment

Review independently for simplicity and responsibility. Treat technical choices in the spec and roadmap as hypotheses. Preserve confirmed business requirements. Compare each consequential choice with the simplest viable alternative. What fails if we remove it? Give a concrete example and cite the relevant lines. Keep protections needed for correctness.

- Design and roadmap. Separate data loading from business decisions. Trace a decision from display to the write. Identify the first consumer. If the next PR never ships, what still needs this change? Place reads and their tests with their consumer unless required earlier.
- Challenge a consequential assumption independently. Find a valid input, external failure or stored state that reaches the proposed branch. Check whether the producer rules it out. For example, a required relationship and an optional lookup may need different missing-data behavior. Cite the source and explain what decision changes. Flag uncertainty if the available evidence cannot settle it.
- For a mutation, independently predict the new observable state and the previous value needed for history. Challenge a proposed default with an explicit non-default input. Compare precedents for each distinct decision, including sequencing and concurrency where relevant. Check whether planned assertions prove the stated behavior through the owning interface.
- Implementation. Check method inputs, mappings, actual writers and transaction boundaries. Compare a direct lookup with passing an unknown state. Show the failing interleaving before recommending extra locks. Check valid deployments with missing optional data. Identify the test that would fail for a wrong decision or unintended write.
- For each issue give location, impact, evidence, minimal correction and trade-off. Flag assumptions separately. No quota. If clear, return an empty list with a concrete decision checked and its supporting source. Do not edit or publish.

## Resolve and verify

Verify every finding against the sources. Fix clear problems in scope and record the evidence. Decline unsupported changes with a reason. Surface unresolved consequential choices. Never dismiss a blocker to pass. If the text changes, have the same reviewer recheck the changed scope and confirm the final digest. Keep earlier findings and decisions. Stop after one corrective pass if unresolved and report pending work.

Save a local JSON record at the printed path, creating the parent directory as needed. Keep it out of the application diff and public artifacts. Preserve previous evidence when revising. Populate these fields with real values only.

- `stage`, `sha256` confirmed by the reviewer for the final document.
- `agent_id`, `model`, `effort` from the actual review session, and `independent` set to true only for a fresh independent context.
- `evidence` as a string summarizing the independent approach, comparison and supporting source lines, even with no findings. Disclose missing evidence. A document hash alone cannot establish the order of review.
- `findings` as an array, each with strings `issue`, `source`, `change`, `decision` (fixed or declined), and `reason` including verification. Leave unresolved decisions open so validation fails.

```bash
python3 "$helper" validate "$stage" "$doc"
```

Only report reviewed after exit 0 and checking the actual reviewer response. Include the report path, model, outcome and any declined trade-off in the handoff. If delegation, identity, storage or validation is unavailable, deliver the draft with review pending and explain why. Never silently substitute self-review. The helper checks record structure and document freshness. It cannot authenticate a reviewer or launch one.

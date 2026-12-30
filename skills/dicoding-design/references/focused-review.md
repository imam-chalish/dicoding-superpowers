# Focused independent review

Run after self-review of a substantial spec, roadmap or implementation plan. Use one fresh read-only reviewer per document. A spec and roadmap prepared together can share one reviewer with separate records if both initial approaches are captured before sharing either proposal. Use a clean context without author chat, scores or previous verdicts. Follow user and host permissions. Never impersonate the reviewer.

## Prepare

Set `$helper` to this skill's `scripts/focused_review.py`, `$stage` to `design`, `roadmap` or `plan`, and `$doc` to the saved document. Use the application checkout and current target ref. For stacked work use the actual parent. Check ref freshness against available evidence. Use a fixed revision only for an explicitly pinned task.

Pass each local document that supplies material requirements or decisions with `--input`. For example, a spec might depend on a brief, a roadmap on that spec and a PR plan on both the spec and roadmap. Select the inputs from current dependencies each time. Omit the flag if none apply. Exclude the document itself, generated reports and unrelated notes.

```bash
python3 "$helper" prepare "$stage" "$doc" --repo "$checkout" --base "$base" --input "$brief"
```

The first line is JSON metadata. The second is the private report path. The helper only reads local data. Keep the metadata with the coordinator and send the resolved base commit to the reviewer. Use two messages to the same reviewer. Respect blind exercise exclusions throughout.

1. **Before sharing the proposal**, send confirmed requirements, scope, constraints, base revision, applicable guidelines and relevant prior human decisions. Separate settled business requirements from suggested implementations. Ask the reviewer to inspect only the base and its tests (for example via `git show <base>:<path>` and `git grep` at that revision). Withhold the draft, solution hints, current diff and earlier verdicts. Wait for a short independent approach identifying owners, the simplest safe sequence and a comparable caller or test for each material decision. If no precedent fits, explain the closest mismatch. Record the first response in `before` at this point. If the reviewer already saw it, use fresh context or report review pending.
2. **Compare with the proposal.** Now send the document, digest, relevant upstream plans and supporting sources. Ask the reviewer to verify and return the digest. For each consequential deviation, cite the precedent and a concrete constraint or failure that explains why it does or does not fit. Compare safety, readability and change cost. Trace one plausible requirement change to the files that would need edits. Use that exercise to expose misplaced responsibilities without implementing hypothetical features. Keep justified differences and challenge unsupported complexity.

Compare every initial recommendation with the final answer, including omissions. For each change or withdrawal, ask what the reviewer learned and where. Trace the same input through both options. A newly verified guarantee or a counterexample can justify changing course. Agreement with the draft alone cannot. If the reason is unclear, request the missing evidence from the same reviewer and keep the concern open.

## Reviewer assignment

Review independently for simplicity and responsibility. Treat technical choices in the spec and roadmap as hypotheses. Preserve confirmed business requirements. Compare each consequential choice with the simplest viable alternative. What fails if we remove it? Give a concrete example and cite the relevant lines. Keep protections needed for correctness.

- Design and roadmap. Separate data loading from business decisions. Trace a decision from display to the write. Identify the first consumer. If the next PR never ships, what still needs this change? Place reads and their tests with their consumer unless required earlier.
- For each proposed or changed branch, including a fallback, trace each outcome to an actual producer, input, stored state or failure. Check relevant validation, callers and storage guarantees. For example, a required field cannot establish that an optional lookup always finds a row. Preserve reachable failures and trust boundaries. Cite proof before removing an outcome or its test. Flag missing evidence.
- For a mutation, independently predict the new observable state and the previous value needed for history. Challenge a proposed default with an explicit non-default input. Compare precedents for each distinct decision, including sequencing and concurrency where relevant.
- Check each planned assertion and data row against the named behavior. Try a wrong result that could look correct with the proposed data. For example, would always choosing the first record pass? Require a reachable input and an observation that distinguishes the two outcomes at the owning layer. Challenge unrelated assertions and repeated checks of built-in rules. When a test moves or shrinks, locate equivalent evidence for each previous guarantee or explain why it no longer applies.
- Implementation. Check method inputs, mappings, actual writers and transaction boundaries. Compare a direct lookup with passing an unknown state. Show the failing interleaving before recommending extra locks. Check valid deployments with missing optional data. Identify the test that would fail for a wrong decision or unintended write.
- For each issue give location, impact, evidence, minimal correction and trade-off. Flag assumptions separately. No quota. If clear, return an empty list with a concrete decision checked and its supporting source. Do not edit or publish.

## Resolve and verify

Verify every finding against the sources. Fix clear problems in scope and record the evidence. Decline unsupported changes with a reason. Surface unresolved consequential choices. Never dismiss a blocker to pass. If the text changes, have the same reviewer recheck the changed scope and confirm the final digest. Keep earlier findings and decisions. Stop after one corrective pass if unresolved and report pending work.

Save the private JSON report at the printed path outside the application diff. Start with the metadata from `prepare` for the final document. Keep `workflow_version` (3), `stage`, `sha256`, `base_commit` and `inputs` together. Verify the reviewer confirmed that digest against that context. Add these fields from the actual exchange.

- `agent_id`, `model`, `effort` and `independent` set to true only for a fresh independent context.
- `before` object with short strings for `approach` (owners and sequence), `precedent` (comparable source lines or nearest mismatch) and `assumptions` (facts the choice relies on, including external decisions and their sources).
- `after` object with `comparison` (simplest safe alternative, concrete outcome and decision with source lines) and `change_impact` (a plausible rule change and affected owners). Record both steps even when the approaches agree.
- `after.revisions` array with one entry per changed or withdrawn recommendation. Supply four nonempty strings per entry, `initial` (original choice), `revised` (new choice), `evidence` (new fact with source location) and `impact` (what differs for the caller or test on the same input). Use `[]` only after confirming nothing changed. Check against `before` and the actual messages, including rechecks.
- `findings` array with strings `issue`, `source`, `change`, `decision` (fixed or declined) and `reason` including verification for each finding. Use an empty list for no findings. Leave unresolved decisions open so validation fails.

```bash
python3 "$helper" validate "$stage" "$doc" --repo "$checkout" --base "$base" --input "$brief"
```

## Reuse and changes

- At handoff and before reuse, validate with the current target and inputs. Check the assumptions against current callers, tests, uncommitted work and product decisions even on a pass. A matching digest cannot establish whether an external decision changed.
- Missing, older or incomplete review evidence requires both steps. Never upgrade an old record by filling in a version or reconstructing the first response. Preserve old evidence privately.
- For a base or input change, compare the reviewed and current state. If only unrelated material changed, retain the original evidence and record the old metadata, changed sources and reason in a private `rechecks` entry before refreshing the metadata and validating again. Never silently refresh a digest. A changed reviewed document itself still needs reviewer confirmation.
- If a decision changed, an assumption failed or its impact is uncertain, review the affected choices against the current context before relying on them. Preserve unaffected findings. Use fresh context for new approaches. If unresolved, leave the affected work pending.

Report reviewed only after exit 0 and checking the actual reviewer responses. Include the report path, model, outcome and any declined trade-off. If delegation, identity, storage or validation is unavailable, deliver the draft with review pending and explain why. The helper checks structure and local snapshots. It cannot launch reviewers, authenticate them, verify message order or judge their reasoning.

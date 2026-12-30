## The Response Pattern

```
WHEN receiving code review feedback:

1. READ: Complete feedback without reacting
2. UNDERSTAND: Restate requirement in own words (or ask)
3. VERIFY: Check against codebase reality
4. EVALUATE: Technically sound for THIS codebase?
5. RESPOND: Technical acknowledgment or reasoned pushback
6. IF AUTHORIZED, IMPLEMENT: One item at a time, test each
```

## Group review fixes

Evaluate each comment separately. Group accepted fixes by what the reviewer needs to verify. Several comments can share a commit when they address the same decision. Split independent concerns even when they touch the same file.

For example, move a rule into the aggregate together with its test and removal of the old check. Keep an unrelated query optimization and its tests in a separate commit. Combine dependent edits if separating them would break an intermediate revision.

When commits are authorized, inspect and verify each group in dependency order. Default to follow-up commits on a reviewed PR. Amend or rewrite only when explicitly requested. For a multi-comment handoff, map comment numbers or thread links to the relevant commit or pending changes and the check performed. List deferred or declined items separately with reasons.

## Close review findings

Before accepting a design or test change from any review, including preflight, compare it with the reason for the current choice, applicable guidelines, human feedback and comparable code. For a new test layer, identify the failure it catches beyond existing coverage. For simplification, identify which guarantee would disappear. If guidance conflicts, cite both sources, explain scope and trade-offs, and resolve the conflict under the repository workflow before assigning a fix. Keep case-specific feedback scoped to its context. Verify the resulting patch against the original guarantee.

For each finding or missing proof, keep a short working note with the failing example, decision and evidence. Include caveats in follow-up reviews even if the verdict says the fix works.

- **Fixed.** Verify the observable outcome and the layer that now owns the rule. For a behavior bug, point to a regression test in the repository or current diff. Show how it catches the original failure and verify it passes after the fix. Reuse adequate coverage. If automation is impractical, document the reason, reproducible alternative and remaining risk. A temporary probe alone leaves a coverage gap. If feedback moves or merges a test, [verify the replacement](verify.md#verify-a-regression) with the old failure before closing the finding.
- **Declined.** Cite the contract, code or test that contradicts the concern. Recheck the closest alternative before defending the change.
- **Open.** Keep unresolved decisions, missing tests and unverified outcomes visible. A passing build or a successful retest of another finding cannot close them.

Recheck affected callers and tests after the last edit. If later edits change a reviewed decision, follow the focused recheck procedure in the [verification guide](verify.md#independent-implementation-review). Distinguish the reviewed revision from subsequent edits.

## YAGNI Check for "Professional" Features

```
IF reviewer suggests "implementing properly":
  grep codebase for actual usage

  IF unused: "This endpoint isn't called. Remove it (YAGNI)?"
  IF used: Then implement properly
```

## When To Push Back

Push back when:
- Suggestion breaks existing functionality
- Reviewer lacks full context
- Violates YAGNI (unused feature)
- Technically incorrect for this stack
- Legacy/compatibility reasons exist
- Conflicts with your human partner's architectural decisions

**How to push back:**
- Use technical reasoning, not defensiveness
- Ask specific questions
- Reference working tests/code
- Involve your human partner if architectural

Check feedback against the current revision. Distinguish questions, preferences and bugs. Continue clear independent items. Test corrections and look for similar patterns in scope. Only reply on GitHub or resolve threads when instructed by the user.

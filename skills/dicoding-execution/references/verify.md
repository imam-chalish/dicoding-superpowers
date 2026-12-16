## Review the diff before handoff

Use the actual PR base, pending changes and new files. Keep this review internal. For each relevant lesson, locate the affected line and the observation that would expose a mistake. A reference to a checklist or an earlier preflight cannot prove the current behavior.

- **Read from the caller.** Which current operation uses each addition? Flag work needed only by a later PR. Trace a business decision back to its owner. Check for a second implementation in a repository, adapter or UI.
- **Challenge complexity.** Mentally remove the extra branch, nullable state, query or guard. What breaks? Check the actual data constraints and concurrent writers before simplifying. Preserve required safeguards. If evidence is missing, name the unverified risk.
- **Challenge the test.** Imagine a different error with the same status, or a successful update with the old value still in the event. Would the test catch it? Check specific outcomes, forbidden writes and relevant event fields. Before removing a test, identify the application behavior it protects and where that behavior is still verified.

Fix issues within scope and rerun affected checks. Report material trade-offs and gaps without adding a new approval step or replacing the repository's preflight.

## The Gate Function

```
BEFORE claiming any status or expressing satisfaction:

1. IDENTIFY: What command proves this claim?
2. RUN: Execute the FULL command (fresh, complete)
3. READ: Full output, check exit code, count failures
4. VERIFY: Does output confirm the claim?
   - If NO: State actual status with evidence
   - If YES: State claim WITH evidence
5. ONLY THEN: Make the claim

Skip any step = lying, not verifying
```

## Common Failures

| Claim | Requires | Not Sufficient |
|-------|----------|----------------|
| Tests pass | Test command output: 0 failures | Previous run, "should pass" |
| Linter clean | Linter output: 0 errors | Partial check, extrapolation |
| Build succeeds | Build command: exit 0 | Linter passing, logs look good |
| Bug fixed | Test original symptom: passes | Code changed, assumed fixed |
| Regression test works | Red-green cycle verified | Test passes once |
| Agent completed | VCS diff shows changes | Agent reports "success" |
| Requirements met | Line-by-line checklist | Tests passing |

## Key Patterns

**Tests:**
```
✅ [Run test command] [See: 34/34 pass] "All tests pass"
❌ "Should pass now" / "Looks correct"
```

**Regression tests (TDD Red-Green):**
```
✅ Write → Run (pass) → Revert fix → Run (MUST FAIL) → Restore → Run (pass)
❌ "I've written a regression test" (without red-green verification)
```

**Build:**
```
✅ [Run build] [See: exit 0] "Build passes"
❌ "Linter passed" (linter doesn't check compilation)
```

**Requirements:**
```
✅ Re-read plan → Create checklist → Verify each → Report gaps or completion
❌ "Tests pass, phase complete"
```

**Agent delegation:**
```
✅ Agent reports success → Check VCS diff → Verify changes → Report actual state
❌ Trust agent report
```


Use evidence from the final diff. State when only targeted tests ran. Never infer that the full suite passed.

## Review the diff before handoff

Use the actual PR base, pending changes and new files. Keep this review internal. For each relevant lesson, locate the affected line and the observation that would expose a mistake. A reference to a checklist or an earlier preflight cannot prove the current behavior.

- **Read from the caller.** Which current operation uses each addition? Flag work needed only by a later PR. Trace a business decision back to its owner. Check for a second implementation in a repository, adapter or UI.
- **Challenge each changed branch.** For each outcome, including fallbacks, follow a concrete value or failure from the producer through validation, storage and other writers. What fails if the branch disappears? Check optional lookups, legacy records, external failures, concurrency and untrusted input where relevant. Remove a redundant branch or its test only with proof. Name uncertain assumptions.
- **Compare the implementation with repo patterns.** Revisit manual checks, repeated error mappings, loops and nested constructor logic in the diff. Look for a simpler rule or operation used elsewhere. Trace a normal input and an edge case through both versions. Check which error reaches the caller. Use mapping for independent transformations and keep explicit iteration when state or early exit makes it clearer.
- **Separate the need for a check from its location.** Trace a raw result through type conversion, domain construction and persistence. Compare nearby methods' return shapes. For a missing relation, distinguish valid absence from broken data. Check where the closest caller handles each case. For a normalized value, check whether its owner already enforces related limits across callers.
- **Check the failure the user sees.** Try a malformed value and a well-formed value just above the allowed limit. Verify the error key and displayed guidance against the actual cause. Where length matters, check units and normalization. For each new boundary, verify the last accepted and first rejected values with durable coverage.
- **Replay a write.** For a cumulative or external effect, trace success, lost response and retry separately from two simultaneous requests. Compare final state, emitted events and downstream effects with a second intentional action. A lock can serialize both requests while still applying both. Flag unresolved retry semantics explicitly.

- **Read the change top to bottom.** Trace one input through the implementation and its test fixture. Can you identify where each value comes from, what decision it affects and what gets written without unpacking nested calls? Name the decision or intermediate result where the flow becomes hard to follow. For mixed sources, verify that submitted fields cannot override trusted values. Check a missing or empty input after splitting guards so a previously skipped lookup stays safe. Remove variables or private methods that only repeat an obvious expression.
- **Trace a UI decision backwards.** Start at a button, warning or preview. Find the rule and the state that drives it. Change one input and predict what changes on screen and what stays saved. Check that prediction against a page test or rendered state. For example, choosing a file may leave Continue disabled until the learner enters a duration. If the reason is hard to find, bring related calculations together or name the decision. Extract a helper only when it clarifies a distinct rule.
- **Challenge the test.** Imagine a different error with the same status, or a successful update with the old value still in the event. Would the test catch it? Check specific outcomes, forbidden writes and relevant event fields. Apply the [coverage checks](#check-test-coverage). Before removing a test, identify the application behavior it protects and where that behavior is still verified.

Fix issues within scope and rerun affected checks. Report material trade-offs and gaps without adding a new approval step or replacing the repository's preflight.

## Check the agreed behavior against evidence

1. Make a short internal list of outcomes from the plan, acceptance criteria and subsequent decisions. For direct fixes use the requested behavior. Include applicable boundary values, unchanged results and state changes while an action is in progress.
2. For each outcome identify its owner and the exact assertion or observed manual result that distinguishes correct from incorrect behavior. A test title, passing suite or branch hit alone is insufficient. Reuse existing proof across layers. Extend the nearest scenario when possible and add a separate case only for a distinct failure.
3. [Verify a regression](#verify-a-regression) for the most consequential or uncertain rules and for distinct guarantees at risk when tests move or shrink. Group cases that expose the same mistake. Skip unrelated changes and equivalent rewrites. No full mutation suite or separate report is required.

## Verify a regression

Predict a plausible mistake, a reachable input and the exact assertion that should fail. Make the fixture distinguish the outcomes.

- For a rejection, keep other inputs valid and assert the specific cause. For a policy boundary, exercise adjacent accepted and rejected values.
- For a rule with several conditions, satisfy the others and flip the condition under test. A fixture with two reasons to reject can hide a missing guard.
- For selection or mapping, use distinguishable values and a non-default target. Check the actual destination and payload, including after refresh or retry when relevant. Derive expectations independently of the implementation.

Reuse a red test run if it shows the same assertion failing for the same mistake and the surviving test passes on the fix. A missing method, build failure or a different test going red does not establish this. Otherwise the implementer runs one deliberate fault at a time. Keep reviewers read-only.

Use a separate disposable copy of the current sources and tests, including pending edits, with isolated services and data. Verify the runner actually uses that copy, starts fresh and selects just the intended case. Disable caches that could retain changes. Never edit the original checkout for this experiment. The helper runs the given command directly in the supplied copy. It cannot isolate services or check the rest of the snapshot.

From the original checkout root, adapt this example to the runner's verbose output. Use a unique case name, literal status markers on its line and a specific assertion diagnostic. Pass the command after `--`.

```bash
python3 "$skill_dir/scripts/check_regression.py" --copy "$scratch" \
  --source selection.ts --test selection.test.ts --replace 'rows[index]' 'rows[0]' \
  --case 'selects the requested row' --pass-mark '✓' --fail-mark '×' \
  --assertion "expected 'A' to be 'B'" -- \
  node_modules/.bin/vitest run selection.test.ts -t 'selects the requested row' --reporter=verbose --no-color
```

- `DETECTED` (0) means the case passed, the fault produced the specified failure and the restored case passed again. Inspect the actual assertion and values before claiming coverage.
- `SURVIVED` (1) means the case stayed green. Check the runner, reachability and requirement. For a real gap strengthen the closest durable test and repeat the same experiment. Avoid adding a new layer just to increase test count.
- `INCONCLUSIVE` (2) includes mismatched files, ambiguous replacements, unrelated errors and unsupported output. If the runner cannot print these markers or exits differently, perform the same three runs manually in isolation. If safe execution is unavailable, report the unverified behavior and reason.

Discard the copy after the experiment. Rerun affected checks and repeat the applicable review after fixes. Summarize the mistake, test and observed outcome, including unresolved gaps. A static scan or a hypothetical result cannot substitute for an observed failure.

## Change checks

From the checkout root run `python3 <skill-dir>/scripts/check_changes.py --base <PR-parent>` using this skill's absolute directory and the actual target ref, including a stacked parent. Use HEAD only for an explicitly local-only check. The script includes committed, staged, unstaged and nonignored untracked files.

For feedback edits, note the pre-edit commit first. Add `--previous <prior-PR-head>` to compare test removals against that commit too. A test added and then deleted within one PR disappears from the base diff. For uncommitted changes, capture the affected tests privately before editing and compare them directly. No extra commit is needed.

- `BRANCH` points to common conditional expressions in changed PHP, JavaScript and TypeScript lines. `CASE` and `ASSERT` point to test declarations, likely data rows and assertions. `REMOVED` gives old line numbers and the reference commit for deleted test code, including changed fixture values. Check those lines with `git show <commit>:<path>`.
- Treat these locations as prompts. They require no waiver and never establish a defect or a pass. Read the whole diff for multiline edits, custom matchers, implicit branches, dynamic cases and changed behavior behind unchanged assertions.

- Advisory PHPUnit warnings flag an assertion before a repository write, a direct Gateway result asserted in an HTTP test, or a local provider with one literal case. Inspect the named method and actual intent. These heuristics cover common syntax only and require no waiver. Existing endpoint REVIEW requirements still apply independently.
- For changed PHP files under `UnitTests`, WARNING identifies a likely rejection below a success for the same operation when either method changed. The script infers groups from method names and uses outcome words and expected exceptions. Check source order and assertions yourself, including providers and ambiguous names. Move confirmed rejections before successes within the group. Leave unrelated groups alone. Warnings do not change the exit code or take `--reason`.
- Default to one successful integration flow per HTTP method and route. Combine compatible assertions in one request. Keep business failures at the owning layer. Do not hide extra requests inside one test to meet a count.
- The script checks changed methods against other cases in touched integration files. It flags repeated requests, data providers and ambiguous routes. It approximates literal URLs, route names and local helpers. Inspect other files, aliases, dynamic URLs, shared setup and providers manually. A clean scan alone cannot prove coverage or uniqueness.
- Resolve each REVIEW before handoff. Merge redundant cases or rerun with one `--reason 'relative/path.php::test_method=specific regression and why a cheaper test misses it'` per retained case. For example, a real database page boundary can duplicate items with equal names even when a mock returns correctly ordered pages. For distinct endpoints caught together, name the routes. No blanket exceptions. Missing, blank or unmatched reasons fail the check. Report retained reasons. The script checks presence, not the quality of evidence.
- For Vitest, read the printed case list in source order. Inspect actual assertions, including dynamic cases the scan misses. For each changed operation check rejections before successes and name the distinct regression each case catches. Merge redundant checks into an existing flow when practical. Keep distinct UI behavior even when the domain rejects the same input. Check integration happy paths separately. Require the independent reviewer to report these checks with evidence.
- Inspect each UI location against the current guideline and nearby component. `UI-TYPE` points to declarations in views and exported hook contracts. Trace imports and decide scope before moving anything. `UI-TEXT`, `UI-ICON` and `UI-STYLE` flag possible text primitive, icon naming, conditional styling or arbitrary value issues. Each location requires a decision. Fix violations in scope and rerun. For a false positive or documented exception, copy the exact key after REVIEW and pass one argument per location, for example `--reason 'UI-TYPE path/view.tsx:14=Private render state used only in this view, outside the shared props rule'`. Verify that the cited rule actually permits the choice. Never waive an explicit prohibition on the strength of a nearby example or passing tests. Missing, duplicate, empty and unmatched entries fail. Inspect RETAINED lines after edits and reassess the current code even when a line number stays the same. Report retained reasons and any pending locations separately from compiler errors. The script checks presence, not the justification. Check multiline expressions, missing files and the full folder manually. A clean scan cannot establish compliance.
- For frontend TypeScript changes the script runs the local project compiler with `--noEmit`, including tests covered by tsconfig. Vitest, ESLint and a build cannot substitute. Compiler failures return nonzero. Fix introduced diagnostics, including affected callers. Compare remaining diagnostics against the same compiler and dependencies on the base before calling them pre-existing. Report unresolved errors separately and never claim a clean project check if it failed.

## Compare the changed mappings and tests

For each new hand-written transformation, compare the actual diff with a concrete equivalent from the repository. If none fits, identify the difference that matters. For each repeated rejection, compare the assertions side by side. Remove repetition only after checking what would still fail if the wiring broke. For example, a mock returning false cannot expose a hard-coded false. Prefer a focused mapping assertion when that risk matters. A rollback or database constraint can require separate evidence.

## Check test coverage

Match each new or changed assertion and data row to the test name, the owner and a specific regression. If a test says it checks a title but also checks access permissions, determine whether the second assertion protects the same outcome. Move it to the relevant scenario if it proves an independent rule.

Group setup, action and assertions in order unless an intermediate observation is itself essential. Keep related assertions together. In endpoint tests verify observable effects after the request. Distinguish fixture setup from testing a dependency directly. When coverage is missing, choose the narrowest owner that can catch the regression before adding assertions.

For validation cases, name the application mistake each case detects. Keep meaningful policy limits, mapping failures and boundary behavior. Avoid repeating a library's own rule matrix. Prefer a direct example for one case unless a shared provider has another purpose.

- For a helper used by one page, check whether a page test already proves its visible behavior. Prefer adding a missing assertion there. Keep separate helper tests for distinct branches or edge cases that are hard to exercise through the page.
- Before moving, merging or removing tests, map every protected input and outcome to a surviving assertion or a verified change of requirement. Preserve distinct boundaries, failure paths and integration guarantees. For example, a page test that rejects an empty string can still accept a one-character value below the minimum. [Check the replacement test](#verify-a-regression) against that mistake. Keep or restore missing coverage and report any unverified guarantee.
- Compare supported UI states with page tests, including empty and populated lists. Check what users can see and do, such as counts and link destinations. Flag missing evidence when a broken rendering would still pass.

## Compare rendered UI with the design

- Before coding, match each in-scope screen and state to its current design frame. Inspect the actual frames via Figma MCP when available. Record deliberate changes requested by the author and defer controls assigned to a later PR.
- Check what the admin sees and can do in each state. For example, compare the empty upload target with the populated preview, the first product with a reordered list, and the picker with items already selected. Trace displayed fields to the read response and keep display-only data out of writes.
- Confirm the browser serves assets built from this checkout. Capture each relevant state at the reference width and inspect it beside the design. Check hierarchy, spacing, typography, copy, images, chips, enabled actions and alignment. Exercise transitions and check a narrow viewport for clipping, wrapping and unreachable controls.
- Fix unintended differences and inspect the updated render again. Report the states checked, intentional departures and any unverified states. Identify fixture data and missing access explicitly. A passing build or DOM test alone cannot establish visual agreement.

## Independent implementation review

For a new decision during implementation, use only the design comparison below. Limit it to the affected callers, guarantees and tests. In the second message share the proposed change and any relevant partial diff. The final review still covers the integrated result.

1. Use the roles selected in SKILL.md. Give each reviewer fresh context, confirmed outcomes, constraints, target base and merge base, relevant standards and review lessons. Follow project or author model and effort preferences. Require read-only work without edits, external posts or delegation. Withhold previous verdicts and the implementation conversation. Parallelize only when permitted. Share no findings between reviewers until both return.
2. **Functional review.** Provide the plan, checkout, scope and diff boundaries. Explicitly assign guideline evidence to this reviewer even when design review runs. Ask them to open the applicable rules, inspect an equivalent caller and its tests, and check the actual diff independently of the plan. Require a concise source → changed location → result for a material rule or an explicit verification gap, even on a clean review. For example, read the text primitive rule and inspect added JSX in new components. Verify this evidence before accepting the result. Verify observable behavior, failure paths, authorization, data integrity, concurrency, regressions and test effectiveness. Independently predict a plausible mistake and identify the fixture and assertion that would expose it. Flag masked failures and missing proof. Ask the implementer to verify uncertain cases using the [regression procedure](#verify-a-regression). Recheck the actual failure and final passing result after fixes.
3. **Design review when selected.** Use a separate agent and two messages. First, give only requirements and base context. Have the reviewer inspect callers and tests from the base revision, without opening the working tree, plan or diff. Wait for a brief independent approach with owners, sequence and precedents by operation. Then provide the actual diff and plan. Compare with the independent approach. Reuse verified planning research once disclosed if the base and assumptions still hold. Focus on deviations and decisions introduced during implementation. For UI changes include design system reuse, component boundaries, state ownership and interaction consistency.

   For each significant deviation, cite a comparable caller or test and show where reuse succeeds or fails. When no equivalent exists, document the nearest mismatch. Apply KISS by comparing equally safe options. Apply YAGNI by identifying the first real consumer. Simulate one likely change and name the owners that must change together. Avoid speculative scaffolding and style-only rewrites. Report a concrete decision even when the current design wins.

   Keep the initial answer. Account for each changed or withdrawn recommendation, including those dropped during rechecks. State the old and new choices, cite the new fact or counterexample and show how it changes the outcome or cost for the same caller. If the diff merely matches the plan, keep any unsupported dismissal open. The coordinator compares both responses and checks the cited evidence.

4. **Scope and evidence.** When sharing the diff, include the relevant script locations and prior revision or earlier test snapshots when available. Both roles inspect the complete diff from the merge base including staged, unstaged and relevant untracked files. For stacked PRs use the actual parent. Identify unrelated edits. Assign the checks below by remit. Functional owns correctness, explicit rules and verification evidence. Design owns structure, pattern fit, maintainability and test design. A sole reviewer covers applicable checks. Give severity, location, input or maintenance impact, supporting source and smallest safe correction. Separate defects from gaps and optional suggestions. No findings quota.
   - **Reconstruct a mutation.** Predict a concrete result independently. Compare the public object after success with the return value, history and write. Trace who supplies defaults and whether an explicit input can be silently replaced. For each special mechanism compare the nearest equivalent operation and verify the claimed failure against real constraints, including lock and snapshot semantics when relevant.
   - **Audit assertions.** Apply the [coverage checks](#check-test-coverage) to every changed assertion and data row. Trace removals across revisions too. Look for interrupted actions, unrelated claims, dependency checks inside endpoint tests and duplicated framework coverage. Explain the distinct regression before requesting more tests.
   - **Challenge assumptions before checking plan compliance.** For every changed branch, reconstruct each outcome from real producers and constraints. Check whether a test invents an impossible state. Distinguish unreachable outcomes from optional data, external input, old records and concurrent changes.
   - **Check boundary changes.** Trace one changed value to its consumer. Compare optionality across storage, lookup, types and use. Imagine the source gains a private field. Would it cross the boundary automatically? Identify the exact mapping and the observable consequence.
   - **Coverage against the plan.** Independently reconstruct the required outcomes and trace each to specific evidence. Identify a plausible wrong result that could still pass, or cite the assertion that catches it. Distinguish missing evidence from a production defect.
   - **Guideline evidence.** Match each applicable requirement or prohibition to the changed lines. Check structure even when behavior passes tests. For example, if the project separates validation from a public action, inspect the action body as well as its helpers. Keep this checklist internal. Cite the rule and code for deviations and distinguish preferences from requirements.
   - **Naming in design review.** Independently read the call as a maintainer would. Try a normal input and a meaningful edge case. Compare what the name suggests with the actual result, failure or state change, even when a nearby implementation uses the same name. For example, a lookup that creates a missing record can surprise a caller expecting a read. Cite the call site and the mistaken assumption a clearer name would prevent. Respect project vocabulary and public compatibility. Avoid blanket naming rules such as requiring a suffix for every nullable return.
   - **Responsibility and maintenance.** Trace one likely rule change through the layer, class or component, and method or hook that owns it. Where would a maintainer edit it? Flag decisions tangled with unrelated state changes, rendering or writes when they obscure the rule or make a change risky. Suggest the smallest clearer arrangement. Skip extractions that only rename an obvious expression or forward arguments.
   - **Ownership and simplicity.** Trace facts from lookup to decision and write. Check whether a caller predicts a business rule or passes an ambiguous default. Identify the first real consumer and what would fail without extra branches, helpers or queries.
   - **Simpler alternatives.** Independently search for a comparable implementation across domains when the diff introduces custom validation or data processing. Cite the source and a concrete input showing why reuse fits or fails. When no comparable example exists, assess the current code directly. Avoid findings based only on line count or syntax preference.
   - **Duplicate coverage and mapping choices.** For a repeated business rejection, cite both tests and say what failure would go undetected if one disappeared. For a custom loop, compare a concrete repository example and its output contract. Flag duplication or a simpler equivalent only when the evidence supports it.
   - **Challenge the chosen contract.** Independently trace the nearest equivalent caller and test. Check whether pass-through data, casts or guards can stay with their existing owner. For any departure, show the concrete consequence of retaining the established contract. For applicable changes, report the actual boundary error and retry outcome, or identify the missing evidence.
   - **Revisit earlier decisions.** For resumed or stacked work, independently compare the earlier implementation with relevant changes on the current base. Check for missed reuse and stale assumptions across layers. Cite the affected caller or test and the consequence for this task. Distinguish required fixes from optional refactors. A newer pattern alone does not make compatible code a defect.

   - **Readability.** Read top to bottom as a maintainer. For UI changes, trace one visible outcome back to the state or action that caused it. Flag a misleading name or scattered rule with a concrete example of what a reader could mispredict. Inspect names, units, conditions, nested mapping and error messages against real inputs. Identify where a reader must mentally reconstruct an intermediate value or translate a formula. Suggest a clearer sequence when it helps. Keep obvious expressions concise.
   - **Consistency and history.** Tie a repeated review concern to the changed line and current project convention. Check names, explicit mappings and test conventions. Avoid applying an old comment mechanically across different contexts.
   - **Test references.** Trace each changed `Tested at` link to the actual call and assertion. Flag indirect coverage presented as a direct test, including dependencies reached through an endpoint. Recommend removing or correcting the link while preserving useful coverage.
   - **Unit test order.** Independently read changed unit tests in source order, including neighboring cases. Group them by operation and use assertions to distinguish rejections from successes even when the script is silent. For an inversion, cite both methods and the minimal reorder. Do not request a new negative case solely for ordering.
   - **Test ownership and strength.** Independently verify each retained integration reason against the route and cheaper coverage. [Check test coverage](#check-test-coverage) for gaps and duplication. Name a plausible wrong implementation that could pass. Isolate one rule at a time with the other inputs valid. Check exact rejection, event, write or visible result at the layer able to prove it.

   Before returning, scan the diff once more against the branch and test locations within your remit. Include changes the script missed and tests dropped since the previous revision. Report supported findings, evidence and remaining gaps concisely. No per-line report is needed.

5. **Reconcile and verify.** The coordinator verifies findings against current sources. When proposals conflict, state the guarantee at stake, compare both options on that guarantee and choose the simplest supported correction. Place additional tests with the owner that proves the failure. Resolve material uncertainty with evidence or surface the decision. Fix supported in-scope issues unless the author requested discussion first. Rerun affected checks. Have each selected reviewer recheck the complete resulting diff in their remit, including earlier findings. Reuse the initial approach for unchanged decisions. Repeat while supported findings remain. Restart with fresh context when the base changes. Stop on a blocker, conflicting requirements or repeated disagreement without new evidence.
6. Report the roles used, actual model and effort, scope, design comparison, disposition of disagreements and verification succinctly. Disclose missing roles or prior exposure to the solution. Never present one pass as two independent reviews. If independent review is unavailable or not permitted, disclose the gap and provide the available work and self-review evidence. Do not claim independent approval or substitute this pass for PR preflight.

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

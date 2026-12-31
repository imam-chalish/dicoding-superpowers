---
name: dicoding-execution
description: Implement, resume or fix a selected Dicoding PR and verify its behavior. Use only for requested code changes. Analysis, review and planning are separate stages.
---

# Execution

## Core implementation principles

- Use a nearby feature to determine ownership. Search across domains for the technical operation before choosing how to implement it.
- Trace inputs from real callers and stored data through to outputs, writes and errors. Preserve supported contracts unless the task changes them.
- Make routine technical decisions independently. Simplify each working change and review the complete diff before handoff.

## Project context

Follow the user's language and scope. Treat the Vault as the project's notes folder. Keep private notes out of published artifacts and flag unavailable evidence.

Identify the checkout, branch, base, working tree and index. Preserve local changes. Read AGENTS.md, docs/README.md, applicable guidelines, project standards, relevant review lessons across PRs, the task, spec and selected plan. For stacked PRs check the actual parent contract after review.

Read one or two comparable implementations and their tests end to end. Check the plan against current code and product decisions. Adapt implementation details when a simpler approach meets the contract. Ask only when an unresolved business, scope or shared-contract decision needs the author's judgment. Give one concrete consequence and a recommendation. Continue independent work.

Read the relevant sections of the guidelines, standards and review lessons in context. Use search to locate them, then read the actual passages and exceptions. Retrieve truncated output. A file listing, a successful command or output discarded via /dev/null provides no evidence of the rule. Carry the applicable rules into the diff review with a concrete line or test for each material decision. State any source you could not check.

## Check the planning handoff

Before implementing or resuming a substantive PR plan, validate it with `scripts/focused_review.py` from the installed dicoding-writing-plans skill. Use the application checkout and current target ref (the parent for stacked work). Choose them independently of the old report. Pass `--input` once per current local prerequisite, omitting it when none apply.

```bash
python3 "$helper" validate plan "$plan" --repo "$checkout" --base "$base" --input "$spec" --input "$roadmap"
```

Read both review steps. Compare the first approach with the final decisions and verify the new evidence and caller impact for each change or withdrawal in `after.revisions`. Check the assumptions against current decisions and callers. Predict a successful outcome and a boundary failure before writing the test. Reuse a valid review when these still match. Follow the planning skill's `references/focused-review.md` reuse rules for changed inputs, base or assumptions. Missing or obsolete evidence needs both steps before coding.

If unresolved, disclose the gap and continue independent work only. Honor explicit overrides. If the companion is unavailable, disclose the missing check and follow the standalone execution workflow. Direct fixes, discussions and routine edits need no new plan. Preflight stays separate.

## Check the proposed implementation against the checkout

A valid planning review establishes which proposal was reviewed. Before editing, derive the smallest implementation from the confirmed outcome, current callers, relevant rules and a working example independently of the proposed solution. Apply the same check when resuming or delegating a slice.

- Compare the expected owners, files and tests with the plan in both directions. Look for omissions and unnecessary work. Trace a boundary input that could contradict the proposal. Inspect sibling directories and imports as well as the main file.
- For UI, check each new component and hook. Locate contracts by consumer scope under the applicable local standard. For example, a page types file may leave a dialog's own props unaccounted for. Check rendering primitives, styles, exports and test placement. For backend work, check whether the caller or framework already handles a proposed guard and whether removing it changes behavior.
- Correct routine omissions and misleading technical choices within scope before coding. Preserve agreed behavior, explicit constraints and the review record. Verify the correction against the actual consumer and include material deviations in the existing handoff. Escalate only unresolved product or shared-contract decisions as above. Never silently change an acceptance criterion to match existing code.

## Choose the implementation before writing custom logic

Choose examples by responsibility when one feature spans multiple operations. Try the existing sequence with its actual transaction and read semantics before adding alternate loaders, overrides or mixed return types. Require a concrete gap for each extra mechanism.

Trace a successful change through public getters, returned objects, events, responses and persistence as applicable. Expose the updated value consistently and name historical snapshots explicitly. Preserve deliberately different contracts such as pending changes. Assign defaults to the owner of the decision. When creating or restoring an object, check whether an unrelated field silently changes a supplied value or masks invalid input.

Compare the guarantees behind a nearby pattern with this operation. Trace required and optional relationships through constraints, joins, return types and consumer checks. A missing record differs from a nullable field on an existing record. Match the query and types to the states that can occur. Check each outcome of every new or changed branch against its producers before coding. Keep guards where input crosses a trust boundary.

When data crosses an API, UI, event or persistence boundary, identify which fields the consumer should receive. Prefer explicit mapping or an existing serializer that defines the contract. Add a hypothetical internal field upstream and check that it stays private. Removing known fields before forwarding the rest leaves future fields exposed. Copying state within the same contract is a separate case.

For each nontrivial operation, identify the behavior the caller needs. Before hand-writing validation, list processing, data mapping or persistence logic, search the repository by operation. Check the applicable guideline, comparable code and its tests, shared helpers and relevant PHP or Laravel facilities. A nearby feature may only demonstrate part of the solution.

Try the simplest established mechanism against a normal case and the boundary that could rule it out. Check types, omitted fields versus explicit nulls, ordering, error selection and stored data where relevant. Prefer the existing pattern when it satisfies the contract. Keep explicit logic for a concrete gap or a clearer business rule. Verify that reason with a focused example or test.

Recheck the plan against the current input and return types, decision owner and write boundary. Try preserving the nearby contract first. If it fails, identify the failing case and the smallest necessary change.

Before resuming work, verify assumptions inherited from earlier steps against the current base and working tree. Trace relevant changes since planning through callers and tests, including newly available shared code. If an earlier decision no longer works, identify the failing case and make the smallest correction within scope. Surface any required change outside scope and keep optional improvements separate.

Before adding or moving a query, mapping or guard, follow the working caller into its dependencies. Inspect the constructors, factories and tests that establish what the returned data guarantees. When fixing review feedback, check whether reusing that path removes the need for the proposed check. For example, if a factory already rejects an invalid combination, use its result and verify the caller handles the failure. Keep any separate check that protects a distinct boundary, such as access to the requested resource.

For a custom mapping, describe the input and output first. Search by operation across features and inspect one matching implementation before writing the loop. For example, for rows keyed by ID compare a nearby `mapWithKeys(...)->all()` against the required key types, duplicate handling and null values. Keep a loop when it expresses the behavior more clearly.

Before adding a rejection test, find the test that owns the rule. Name the distinct failure the new test would catch. If it only repeats an Aggregate rejection through a Repository, exercise the lookup and save on the successful path instead. Keep separate coverage for a real mapping, lookup or transaction risk.

## When implementation changes the design

If a discovery invalidates a reviewed assumption or introduces a consequential unplanned choice, check it **before dependent code spreads**. Examples include a new shared contract, moving rule ownership, changing persistence or transaction guarantees, and introducing another source of UI state.

Trace the failing case and try the closest existing approach. When permitted, request a focused independent design review of just that decision using the two messages in [the review procedure](references/verify.md#independent-implementation-review). Verify the conclusion, record the decision and adjust affected tests before continuing. Reuse a review already covering that choice. Escalate only unresolved material decisions, disclose any unavailable review and continue unrelated work. Keep routine implementation details in self-review.

## Work one behavior at a time

For frontend work, trace one user action from the state it changes to the decision and visible result. Group related logic by that flow even when the screen places controls elsewhere. Derive display values from their source when possible. Keep a separate draft when Apply or Cancel gives it a distinct lifetime. Name decisions in feature terms, such as whether a learner can continue. Keep a malformed response distinct from a valid empty state.

Write production code and test fixtures in the order a reader needs the values. Among comparable implementations that meet the contract, prefer the one that makes the data flow easiest to follow.

- When a call hides how inputs are assembled, separate preparation, execution and response handling. For example, in an Action, collect allowed form fields in `$input`, assign the resource ID from the route and the actor ID from the session, then pass `$input` to the UseCase. Keep the existing validation boundary.
- Read each new or changed call site before opening the implementation. Predict the purpose, possible results and side effects from the name and context. Check the signature, return paths, errors and writes against that prediction. Choose a name that makes the caller's next decision clear, especially when a value can be absent, defaulted or transformed. Check copied names too. Keep established terms when the context already communicates the contract.
- Name a business decision when a reader would otherwise need to interpret a comparison inside a constructor or compound condition. For example, `$isDigitalVoucher` tells the reader what a boolean argument means. Preserve short-circuit guards when extracting values.
- If a nested map, spread or ternary obscures a transformation, name the result first. For example, build the product options before adding a default choice. Keep simple expressions inline. Introduce a private method only when it clarifies a distinct responsibility.

1. Follow the [TDD guide](references/execute.md). Identify an observable outcome, confirm the relevant failure, make the smallest change and rerun. For bugs, [reproduce and trace the cause](references/debugging.md). For refactors, establish passing coverage first.
2. [Simplify the working change](references/execute.md#refactor---clean-up) before moving on. Revisit each custom check, loop and helper in the actual diff. Even when the behavior is necessary, check for a simpler existing mechanism, repeated data across layers and expressions that hide intent. If you cannot point to an example that justifies it, search again and simplify where possible. Rerun affected checks. When replacing a data shape, check a representative older input against the caller or its tests. If the caller is unavailable, identify the assumption and the integration check still needed.
3. [Review the complete diff](references/verify.md#review-the-diff-before-handoff), including new files. Before staging or requesting review, compare the actual file tree and changed lines against the rules and sibling you inspected. Trace each applicable explicit guideline to the changed code. Resolve discrepancies yourself and repeat on the final diff after fixes, even if independent review is skipped. Check responsibility within the class or component as well as across layers. Check behavior, ownership, naming, explicit mappings and whether the tests catch a plausible regression. For UI work, [compare each rendered state with its design](references/verify.md#compare-rendered-ui-with-the-design) in the correct checkout. Follow repository build and test rules.

Use [delegation](references/delegation.md) only when authorized and useful for independent changes with clear file ownership and isolated tests. Verify the combined result yourself. Keep sequential work together.

## Local commits during implementation

For requested implementation work, default to one local commit per coherent, verified behavior with its tests. Follow explicit instructions and checkout rules first. If the author asks for an explanation first, will commit personally, or says "jangan commit dulu", preserve the index unless specific staging was requested. Leave later author-requested UI or readability revisions unstaged for inspection unless asked to commit them.

- Establish the starting HEAD, actual PR parent and existing edits. Work in dependency order. Group steps that would otherwise break callers or tests. For example, verify shared cropping against the existing cover before adding photo editing, then handle reordering separately if it can stand alone.
- For follow-up PR revisions, [group fixes by review question](references/feedback.md#group-review-fixes) and trace each addressed comment to its verification and commit when available. Respect the author’s staging and commit instructions.
- Before staging, compare the actual diff with the proposed commit boundaries. If a reviewer must verify unrelated decisions or independently testable responsibilities, split by review question and include the corresponding tests in each commit. Keep each intermediate revision working. For example, a new component and its tests can land first, while switching the route and replacing the old entry point may need to land together.
- Recheck the incremental diff against its parent. If a check relies on later changes, reorder the commits or combine the dependent edits. Use the repository’s size guidance as a prompt to inspect scope. Avoid automatic splits by layer, file count or line count.
- At each boundary run focused checks and inspect the incremental diff. Stage only owned paths or hunks. Inspect the staged patch and run `git diff --cached --check`. Never include unrelated edits or generated bundles. If existing staged work prevents isolation or checks fail, preserve the user's work, resolve what you can and report any uncommitted scope.
- Verify each resulting commit, then continue automatically. Keep the full independent review at the end even when an individual decision was reviewed earlier. Verify fixes and commit them separately during the initial implementation. Preserve history unless rewriting was explicitly authorized.
- Track material changes to the plan as you go. At handoff give commit hashes by behavior, the base for inspecting the whole diff, uncommitted changes, and concise plan → actual → reason notes. Distinguish user feedback from implementation choices. Update the ownership map only where it changed and suggest focused manual checks. No extra report file is required.

## Independent implementation review

Honor the author's explicit review instructions and required repository reviews. Choose the scope and roles below when independent review is permitted.

1. **PR implementation plans, new features and major refactors.** After the last task, checks and self-review, dispatch a fresh read-only functional reviewer for the entire change, including earlier work when resuming.
2. **Standalone fixes and feedback.** Use independent review for material regression risks or consequential design decisions. Self-review routine isolated edits, copy changes and typos.
3. **Select the roles for either reviewed path.** Add a separate independent design reviewer for new domain models, shared contracts or components, cross-layer refactors, transaction or locking changes, complex UI state or significant departures from existing patterns. Classify by impact, not line count. Straightforward changes following an established contract need only the functional reviewer.

Run the [change checks](references/verify.md#change-checks) during self-review before staging or dispatch, including when independent review is skipped. Resolve every UI location against the current rules and its consumers. Fix violations, then rerun on the final diff. Supply individual evidence for false positives or documented exceptions only. Check pending locations even when the compiler has baseline errors. Disclose unresolved checks and withhold a clean verdict. Reuse results for an unchanged diff. Include the applicable guideline sections and a request for independent rule-to-code evidence in the functional review prompt. Follow the [review procedure](references/verify.md#independent-implementation-review). Run the selected roles in parallel when permitted. Keep their findings separate until both finish. Obtain the design reviewer's initial approach before disclosing the proposed solution to them. Check any changed recommendation against new evidence. Require a final pass over each changed branch and assertion, including coverage removed during fixes.

Reuse a completed review only for the same diff and base. After fixes, repeat the independent review and verification loop in references/verify.md until the final diff has no outstanding supported findings. Never treat an earlier pass as approval of later changes. Reviewers return findings directly without dispatching others. Verify [feedback](references/feedback.md) against the code, address supported findings within scope and rerun affected checks. Respect requests to discuss findings before editing.

Before assigning fixes, apply the [review decision checks](references/feedback.md#close-review-findings), including when coordinating repository preflight. Before closing a review, reconcile findings and explicitly mentioned coverage gaps using [the closure checks](references/feedback.md#close-review-findings). Report remaining gaps even when the reviewer finds no additional defects.

## Verify and report

Before handoff, [check the agreed behavior against evidence](references/verify.md#check-the-agreed-behavior-against-evidence). Include plan acceptance criteria and later decisions. For risky rules and tests moved or reduced, [verify that the intended assertion fails](references/verify.md#verify-a-regression) with a realistic mistake. Reuse a matching failing test run or use `scripts/check_regression.py` in isolation. Report surviving mistakes and missing proof separately from defects.

Within each unit or UI test group (including Vitest) for the same operation, place rejection cases before success cases in source order. Check the final method order after edits, including review fixes. Keep independent operations separate and preserve test independence.

Before adding or retaining a `Tested at` reference on changed code, open the test and check what it calls and asserts. Cite an endpoint integration test on the relevant Action or Specification. For a Gateway or other dependency, cite only tests that exercise it directly. Omit the reference when coverage is indirect. Do not add a test solely to fill the annotation.

For PHP, JavaScript or TypeScript changes, run the [change checks](references/verify.md#change-checks) before handoff. Note the prior commit before feedback edits. Include `--previous` when comparing test changes across revisions. Default to one integration happy path per endpoint. Inspect unit order warnings manually. Resolve every flagged integration scenario by merging redundant checks or recording specific evidence with --reason. Include test files in type checking.

Follow the [verification guide](references/verify.md). For a material choice, briefly cite the comparable implementation and the case that determined reuse or custom logic. Report observed results, checks run, deviations, remaining gaps and blockers concisely. Distinguish mocked behavior from verified integration.

Local commits never imply permission to push, open or update a PR, or post comments. Only perform those actions when requested. Follow repository preflight and user model preferences when applicable. Update notes only as requested or required. After a verified draft update, follow authorized cleanup rules and retain reports.

## Upstream references

Use the relevant steps, completion contract and final review in [executing plans](references/upstream/executing-plans.md). Consult [TDD](references/upstream/test-driven-development.md), [debugging](references/upstream/systematic-debugging.md), [review responses](references/upstream/receiving-code-review.md), [verification](references/upstream/verification-before-completion.md), [dispatch](references/upstream/dispatching-parallel-agents.md) and [handoffs](references/upstream/subagent-driven-development.md) as needed. Local scope and authorization govern all actions. Keep upstream snapshots intact.

---

Adapted from [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills). See the [MIT license](LICENSE.superpowers). No separate Superpowers installation is required.

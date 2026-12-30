---
name: dicoding-writing-plans
description: Split a Dicoding task into reviewable PRs, create a roadmap, or write and revise a detailed implementation plan for one PR before coding.
---

# Writing Plans

## Project context

Use the language requested by the user. Treat “Vault” as the project notes folder identified by the user or repository instructions. Use available project standards, examples, and review notes. If a source is unavailable, identify what could not be verified. Honor repository requirements and keep private notes outside public artifacts. The bundled upstream texts are methodological references. Follow the scope and authorization rules in this skill.

## Focused review before handoff

For a saved roadmap or implementation plan with substantive changes to behavior, architecture, shared contracts, PR boundaries, persistence or tests, follow the [focused review procedure](references/focused-review.md) after drafting and self-review. When permitted, explicitly dispatch one fresh read-only design reviewer for both steps of that procedure. Capture the independent approach and its assumptions before sharing the proposal. Keep that first response intact. For each changed or withdrawn recommendation require new evidence and its effect on a real caller in the comparison. Use [the helper](scripts/focused_review.py) to validate the final document, current target base and relevant local inputs before handoff. Apply the [reuse rules](references/focused-review.md#reuse-and-changes) to prior reviews. Deliver available work and disclose pending review. Honor explicit user overrides.

For a material change to a shared contract, ask the reviewer to reconstruct the closest existing flow from its caller and tests independently. Try keeping that contract. Cite the first input or failure that requires a different design, or flag an unsupported deviation. For repeatable writes, check the outcome of replaying a completed request.

For an implementation plan, include this check in the reviewer instructions. In step one, derive the expected owners from a comparable caller, its tests and the applicable guideline section. In step two, compare those owners with the proposed file map, including nested components. Identify missing or unnecessary files by their consumers. Return one concise rule or precedent and the affected path, even when the map fits. Respect optional conventions.

For UI plans, ask the reviewer to trace one action through the proposed code owners to the visible result. Check what changes and what stays saved. Flag unclear ownership, duplicated state that can drift or details that obscure the deciding rule. Give a concrete consequence.

Skip for discussion, isolated wording edits and small routine work. Reuse a valid review of unchanged decisions when the base and requirements still match. Do not duplicate a builder check or automatically start the next stage.

When consuming a substantive saved spec or roadmap, validate it with its own stage, intended base and inputs. If evidence is missing or stale, include the relevant upstream decisions in the next independent review. Check the required outcome and a boundary failure before prescribing methods or tests. Never label the upstream document reviewed without its own evidence. Do not edit unrelated documents.

## Method and boundaries

Use the full [writing plans guide](references/upstream/writing-plans.md) from Scope Check through Self-Review. Preserve file maps, task sizing, shared constraints, risks, contracts, assertions and verification. Convert commit steps into proposed boundaries. For roadmaps use the scope and PR split checks below. Audit both new and revised documents.

Use only the upstream sections relevant to the current stage. Local instructions govern scope, presentation, storage and authorization. Upstream references do not automatically trigger other skills, scripts, servers, worktrees, approvals, staging, commits, publication or cleanup. Preserve upstream documents in full. Compare changes against local adaptations and retest when updating them.

Check available evidence and existing decisions before asking questions. Distinguish business requirements, visible behavior and implementation choices. A layout alone does not determine storage. Resolve routine details using project conventions. Ask only about material gaps that affect the requested work. Keep authorization separate from design decisions.

## Scope and discussion

Start with the PR map and one concrete flow. Recommend a split directly. Respect settled decisions. In interactive mode cover one topic at a time. Reopen architecture only when multiple viable options remain, no clear winner exists, consequences matter and user preference is decisive. When delegated, recommend and proceed. Do not turn product assumptions into rules.

For roadmap requests stop after the split. For one PR focus on that PR. Do not implement code, move existing documents or change the index while planning. Answer questions in chat unless writing is requested.

## Ground the plan in evidence

For a change spanning several decisions, pick precedents by operation. One example may explain how to mutate an object while another shows how to load it safely. Try composing existing operations first. Before proposing a special path, show a real failure under the current transaction, data or API guarantees. A mock alone cannot establish that an interleaving is possible.

For mutations, walk one concrete before → after example through current state, historical values, emitted results and storage where applicable. Identify who supplies defaults on creation and who restores existing values. Check omission, explicit values and invalid input separately. Keep these checks in the reasoning and document only consequential choices.

Separate confirmed outcomes from inferred edge cases. For each new or changed branch, including defaults and missing values, trace every outcome from a concrete producer to its consumer. Check constraints, validation and other writers, including imports or older records where relevant. Drop a scenario only when the evidence excludes it. Preserve checks for untrusted input and real failures. If evidence is missing, state the uncertainty and its consequence before turning it into a requirement or test.

For a single test, limit research to relevant behavior and reviews and include a concrete assertion. For roadmaps and PR plans, identify the task notes folder, checkout and base. Read requirements, shared and local specs, card, PRD, discussion, relevant Figma frames, predecessor contracts, AGENTS.md, project guidelines, testing standards and cross-feature review lessons.

Read the actual passages before choosing files. Use search to locate a rule, then inspect the surrounding section, including exceptions. Redirecting output to /dev/null, listing filenames or reading headings alone cannot establish compliance. Retrieve any truncated passages. Distinguish explicit requirements, local standards and optional precedents.

For each material operation, inspect the nearest implementation, its directory and tests on the target base. Derive the [file map](references/implementation-plan.md#file-structure) from real consumers. Check nested components individually. Include the relevant rule and comparison beside the proposed files, then recheck the map before review. Keep this evidence brief.

Trace comparable code and tests. Inspect existing files and comments across stacks. Distinguish existing contracts from proposed APIs and unmerged dependencies. When the spec is missing, use recorded decisions, flag material gaps and detail independent work.

When revising a plan or continuing earlier work, compare the original design and completed steps with relevant changes on the current base. Use the recorded revision or earlier PR when available. Check whether new abstractions, contracts or conventions change decisions in earlier layers. Include required revisions and their tests in the plan, even across PR boundaries. Explain any dependency on another PR. Keep compatible work and list optional refactors separately.

For a consequential design choice, start with the same operation or entity in the same module. Widen the search when it leaves a gap. Compare inputs, return shape and types, who owns each decision, and where side effects occur. Trace any value passed through unchanged to its first consumer. Consider building it there using available data. Check the cost of extra reads, stale data or lost atomicity before moving it.

Before proposing a new query, mapping or validation, follow the closest caller through its dependencies, including constructors and factories, until you find where the behavior is enforced. Check the tests for what callers can rely on. In the relevant task, cite the closest example and name the method to reuse. Justify any departure with a concrete input or failure the closest contract cannot handle. A distant precedent alone does not justify a change. Keep routine matches brief.

## Analyze complexity before choosing structure

Follow the main path and variations that change the outcome. Identify who owns data, when it changes, possible interruptions or overlapping actions and the evidence needed. Derive modules and file boundaries from these observations. Apply the [complexity checks](references/implementation-plan.md#complexity-analysis) proportionally.

For writes with cumulative or external effects, distinguish concurrent operations from a retry after success with a lost response. Predict the stored result and side-effect count in both cases. For example, distinguish retrying a credit grant from intentionally granting the same amount twice. Identify how the system can tell them apart. If intent is unspecified, record that decision before prescribing a deduplication mechanism. Include the expected user-facing failure and the test that would expose the wrong outcome.

Separate sourced needs, technical consequences and proposals. For each addition identify what would fail without it. Simplify where there is no concrete need.

For blind exercises establish permitted sources and the reference revision before searching. Exclude the target solution, descendants, reviews and documents revealing it, including examples and review indexes. Disclose prior exposure. Base decisions on allowed evidence. Compare only after planning. Evaluate coverage and unresolved decisions independently of the final solution's size and structure.

## Split from the reviewer's perspective

Aim for the fewest PRs a reviewer can assess confidently. Follow current repository guidance (including `docs/guidelines/review/review.md` where available). Compare two or three similar merged PRs when available. Match the behavior, risk and dependencies. Inspect which changes and tests shipped together, what was deferred, and whether reviewers requested a split. Link the closest examples in the roadmap and say how they affected the recommendation. A large merged PR alone does not justify another. If history is unavailable, label the proposal as snapshot-based.

For a feature spanning all three layers, consider these three review boundaries first. The count depends on the work.

1. **Domain** — business rules and their tests. Related operations can share this PR even when they use separate aggregates.
2. **Web** — connect requests, persistence and responses. Keep a single-use parser or mapper with its caller.
3. **UI** — screens, interactions and the read paths they first consume.

Skip unused layers and combine small, tightly coupled changes. Place cross-layer files where needed to prove the behavior. Keep tests with the change they prove. For each new field, query or permission, name the first caller. If only a later screen needs it, move the read path and its tests to that PR. Keep independently required contracts, migrations and rollout prerequisites with the behavior that needs them.

Use one review question and observable evidence per PR. Within it, use **commits** for coherent changes and **tasks** for checkable implementation outcomes. Independently testable components can stay together.

Before adding a PR, compare one PR with coherent commits against the proposed split.

- Trace one user action from input to visible result and tests. Keep a list, its search, filters, counts and pagination together by default when they share one query and screen. If adjacent PRs revisit the same contract, files and tests, prefer separate commits unless splitting removes a concrete risk.
- Split when each part has a distinct review question and a useful outcome, or when a rollout prerequisite needs independent verification. For example, a new import workflow can ship independently of a reporting dashboard. State what still works if the next PR never lands and what becomes easier to verify.
- Estimate meaningful changes from the likely files and tests, separating generated assets. Apply the repository's size guidance and exceptions. At a review threshold, look for a separable behavior. If splitting would fragment one flow, explain why it stays together and give the commit order. Reassess against the detailed plan and actual diff.

Keep intermediate builds working and unfinished flows hidden. In the roadmap, summarize the deciding evidence once and keep each PR focused on one review question.

## Choose the document

- A task-level `plan.md` covers the outcome, scope, order, base, dependencies, parallel opportunities and evidence per PR. Link requirements, spec and individual plans.
- Preserve existing paths. For a new substantial PR use `pr/<number-name>/plan.md`. Keep tasks inside the plan unless separate handoff is needed. Detail the requested PR and keep later ones brief until dependencies stabilize.
- Explain affected tasks when contracts change. Preserve valid decisions, personal notes and checklist progress.

## Preview the proposed diff

Use neutral, concise prose. Show purpose, boundaries, file changes, sample contracts, observable outcomes and important failures. Show each fact once. Link design rationale to the spec. Avoid tutorials, conversational prompts and rhetorical questions. Keep roadmaps compact.

For substantial plans read the [implementation template](references/implementation-plan.md). Open with a [change preview](references/implementation-plan.md#change-preview) and link to execution steps. Keep dependencies, risks and blockers visible. Put detailed TDD steps in collapsed Obsidian callouts such as `> [!example]- Contracts and assertions`. Prefix every line inside, including blank lines and fences, with `>`.

Before listing a Laravel FormRequest test, identify the application behavior it proves. If the change only declares built-in rules such as `required|string|enum`, keep the rules and skip standalone validator tests, even if a nearby feature has one. Test custom normalization or cross-field logic in the Request when it owns that behavior. If omitting a field preserves a stored value, test the resulting value where the application makes that decision.

1. Map exact relative paths and actions for source, tests and supporting files. Identify callers and reasons for separation. Link verified examples with line numbers.
2. Show structure and behavior using consistent sample values. Include ownership of validation, transaction boundaries, persistence mapping, constraints, rollback, state and integration failures where relevant.
3. Break work into small reviewable outcomes. Specify inputs, outputs, signatures, payloads, responsible files and failures. Distinguish examples from actual code. Avoid duplicating the implementation.
4. Specify fixtures, exact assertions, expected initial failure, smallest implementation and verified repository commands. For existing behavior start from a green baseline. Separate mock, database and browser evidence. Propose commit boundaries independently of task size.
5. Connect review lessons to specific files. Trace each output to its consumer. Mark blockers and never report planned tests as completed.

## Make the plan easy to follow during execution

For complex changes, open the implementation plan with one compact map using the same example throughout. Integrate it with the file map. Show proposed names, existing owners and new responsibilities. For a small change a sentence is enough.

- UI: show the component tree, who owns each draft and when it resets. Trace one action through callbacks to the visible result. Contrast Apply, Cancel and Save using draft and persisted values.
- Backend: show callers, the decision owner, the transaction and the observable result on success or failure.
- Plan commits in dependency order within the PR. For each, name one question a reviewer can answer, the affected files or hunks, the observable outcome and the focused check that can pass at that point. Pair each change with its tests. Keep planning read-only with respect to Git.
- A single user action can involve several review questions. Separate a business rule, its persistence and the endpoint when each can be verified independently. Keep coupled changes together if splitting would break a caller, build or test. Avoid quotas by layer, file count or line count. A shared prerequisite can stand alone when it preserves existing behavior and has a regression check.

## Dicoding audit

After drafting or revising a roadmap or completing plan self-review, check the actual document against current standards and review lessons. Prefer guidance applicable to the reference base over older examples. Disclose unavailable evidence.

Apply these checks where the change introduces the corresponding risk. Record the evidence in the relevant task and keep unresolved decisions visible.

- **Rule ownership.** Trace who loads the data and who decides the outcome. In the domain, let repositories supply current data and aggregates or value objects apply business rules. Reuse the rule for derived UI permissions when appropriate. If skipping a lookup makes the caller predict a domain decision, compare a direct lookup before introducing an unknown state. Check whether successful events still describe the material change when other fields stay equal.
- **Contract semantics.** Trace each decision input from its source to the caller and consumer. Distinguish omitted values and skipped lookups from confirmed empty or negative results. Verify that names, types and defaults preserve those meanings. Define what happens when a required fact is unavailable.
- **Rejected changes.** Specify an assertion that would fail for a different rejection and what must remain unchanged. A generic error status may pass for the wrong reason. Remove proposed tests that only run built-in rules and inspect validation errors. Keep coverage for application behavior and any explicitly required contract tests. Check state, emitted events and writes where applicable, including any intentional side effects. Assign each assertion to the layer that can prove it. A mock can prove a write was never requested. Proving rollback requires database evidence.
- **Backfills.** Check existing constraints and valid deployments with zero, one or multiple matches. Only require an exact count when a different result violates a real requirement. Distinguish safe no-ops from ambiguous or destructive updates.
- **Concurrent writes.** Show the interleaving that would break the rule under current protections before prescribing another lock. Trace competing operations, including deletes, foreign keys and cascades. Compare transaction boundaries and lock order across paths. Plan a two-connection check in both orders with expected outcomes and final data. Flag unverified assumptions about isolation, stale reads or deadlocks.

1. Trace each PR from behavior to owner, input, output and proof. Review naming, permissions, VO and aggregate responsibilities, explicit mappings and cross-PR contracts.
2. Default to one integration happy path per HTTP operation, including GET in UI PRs. Combine related assertions. For each additional scenario on the same endpoint, name the distinct regression and why a unit or page test cannot catch it. Test rejections in the owning unit and display states in page tests. Unit-test Specifications when they own a decision. Cover each Repository from lookup through save in one complete flow.
3. Add failing integration scenarios when requested by reviewers or agreed for a specific need. Identify what mocks cannot prove and provide separate database verification. For each planned assertion or data row, match the test name, owner and distinct regression. In the folded checklist for a risky or moved rule, pair a plausible mistake with the input that exposes it and the exact observable difference. Keep other conditions valid. Plan how to verify the test fails for that reason during execution. When moving or reducing tests, map each existing guarantee to its replacement assertion or the decision that removed the requirement.
4. Fix conflicts within scope. Check summaries, tasks, commands, test names, Tested at references and handoff. Report discrepancies elsewhere without editing unrelated files.
5. Read with callouts collapsed. Ensure the purpose, changes and important outcomes remain clear. Compare examples with contracts, fixtures, assertions and the spec. Reconcile cross-PR decisions in the spec when authorized or flag the gap.

### UI plans

Group UI tasks by user-facing behavior, then map each behavior to its code owners. Use the feature's vocabulary to describe what changes and why. Identify where incoming data becomes usable by the feature. Leave routine variable names and helper choices to implementation.

Apply the relevant UI review lessons (U1–U6 where available) to the proposed files and tests. Keep detailed checks inside the implementation callouts. Skip form and mutation steps for read-only screens.

- **Data and rendering (U1–U3, U5).** Trace a real value from its source through props to the screen. Name the owner of editable state, derived labels and permissions. Reuse nearby controls and keep helpers local until another caller needs them. For React, compare JSX with a reviewed example. Check imports, multiline props and callbacks, and move complex decisions out of nested expressions.
- **Interaction and outcome (U4).** For each changed action, specify the initial state, user input and visible result. For saves, check the submitted values and what the user sees after the server responds, including refreshed data and dialog state. Cover relevant failures, preserved input, retry and stale responses. Keep related assertions in one page test when they follow the same interaction.
- **Verification (U4, U6).** Look up the repository commands for focused page tests, lint, type checking and build. Include applicable commands and protect existing build output. For visual changes, specify what to compare in a browser at the reference width and on a narrow screen. Pick data that exposes layout issues, such as long labels or mixed item states.

Use the user's preferred language and the repository's programming language. Keep chat summaries short.

---

Adapted from [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills). See the [MIT license](LICENSE.superpowers). No separate Superpowers installation is required.

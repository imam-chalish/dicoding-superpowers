---
name: dicoding-execution
description: Implement, resume or fix a selected Dicoding PR and verify its behavior. Use only for requested code changes. Analysis, review and planning are separate stages.
---

# Execution

## Project context

Use the language requested by the user. Treat “Vault” as the project notes folder identified by the user or repository instructions. Use available project standards, examples, and review notes. If a source is unavailable, identify what could not be verified. Honor repository requirements and keep private notes outside public artifacts. The bundled upstream texts are methodological references. Follow the scope and authorization rules in this skill.

## Method and boundaries

Use [executing plans](references/upstream/executing-plans.md), especially Work the Steps, Completion Contract and Final Review. Keep local evidence in place of a ledger. Use repository preflight for final review when applicable. Consult [TDD](references/upstream/test-driven-development.md), [debugging](references/upstream/systematic-debugging.md), [review responses](references/upstream/receiving-code-review.md) and [verification](references/upstream/verification-before-completion.md) as needed. For authorized delegation use [dispatch](references/upstream/dispatching-parallel-agents.md) and [handoffs](references/upstream/subagent-driven-development.md). Preserve prior work, avoid duplicate reviews and follow local model preferences.

Use only the upstream sections relevant to the current stage. Local instructions govern scope, presentation, storage and authorization. Upstream references do not automatically trigger other skills, scripts, servers, worktrees, approvals, staging, commits, publication or cleanup. Preserve upstream documents in full. Compare changes against local adaptations and retest when updating them.

Check available evidence and existing decisions before asking questions. Distinguish business requirements, visible behavior and implementation choices. A layout alone does not determine storage. Resolve routine details using project conventions. Ask only about material gaps that affect the requested work. Keep authorization separate from design decisions.

## Check the planning handoff

Before implementing a substantive PR plan, run the companion planning skill's validator on the selected document. Resolve the helper from the installed dicoding-writing-plans folder.

```bash
python3 "$helper" validate plan "$plan"
```

Read the report and check that the relevant base and requirements still match. On missing, stale or incomplete evidence, follow the focused review procedure from dicoding-writing-plans for this plan before coding. Reuse existing valid evidence. If the check still fails, report the reason and continue safe preparation only until resolved or the user explicitly proceeds without review. Honor explicit overrides. If the companion is unavailable, disclose the missing check and follow the standalone execution workflow. Do not require a new plan for direct fixes, discussions or small routine work. Repository preflight remains separate.

## Confirm the target

Identify the checkout, branch, base, working tree, diff and index. Preserve user changes. Read the target AGENTS.md, docs/README.md and applicable guidelines, project standards, cross-PR review lessons, task, active PR plan and related spec. Read one or two comparable implementations and tests end to end. For stacked PRs verify the actual predecessor contract after review.

Search by operation as well as feature. Start with a nearby example for layer ownership. Before hand-writing validation or list processing, look across domains for the same operation, including PHP or Laravel facilities and existing Dicoding helpers. Check the actual caller, validator and tests for compatible types, optional values, ordering and errors. Prefer the simplest matching pattern. Keep explicit logic when the contract needs it.

Compare the plan against the code, latest product decisions and user scope. Use current conventions for routine deviations. Report business or shared-contract conflicts and ask only about necessary decisions. Continue independent work. Avoid extending into the next PR, demanding new documents or redoing completed work.

Own routine technical decisions within the agreed scope. Choose names, existing helpers, validation placement, iteration style, method boundaries and test cases using the contract and repository conventions. Apply and verify those choices directly. Ask only when an unresolved decision materially affects business behavior, scope or a shared contract and needs the author's judgment. Explain the consequence with one concrete case and recommend an option. Honor explicit requests to review first or delegate the decision.

## Work one behavior at a time

- Follow the [execution and TDD guide](references/execute.md). Define an observable outcome. For bugs, reproduce first, trace inputs and test one hypothesis. Confirm the initial failure is relevant, implement the smallest fix and rerun. Preserve proven behavior in refactors. Use [debugging](references/debugging.md) for unexpected results.
- After each behavior passes, [review and simplify that change](references/execute.md#refactor---clean-up) before starting the next one. Rerun affected tests after edits.
- Use [delegation guidance](references/delegation.md) only when authorized and beneficial. Require independent work, stable contracts, separate file ownership and isolated test environments. Specify scope, references, evidence and no publication. Avoid contention over migrations, databases, builds or the index. Verify the combined diff and integration yourself. Work directly when tasks are sequential.
- [Review the actual diff](references/verify.md#review-the-diff-before-handoff) against the spec, code patterns and review history. Treat proposed mechanisms in the plan as revisable when a simpler implementation preserves the contract. Avoid redundant preflight passes. Evaluate [feedback](references/feedback.md) on its merits and look for similar issues within the active diff.

## Independent implementation review

After local checks and self-review, use [the independent review procedure](references/verify.md#independent-implementation-review) before handing off substantive implementations. This includes changes to business rules, contracts, persistence, layer ownership or multi-step interactions. For these changes explicitly dispatch one fresh, read-only reviewer when permitted. Skip isolated routine edits, discussion and unchanged work already independently reviewed at the same scope and base. Honor the author's explicit review instructions.

This review examines the actual code, separate from planning and repository preflight. It does not authorize staging, committing, publishing or running preflight. A reviewer assigned this pass returns findings directly without starting another review.

## Verify and report

Follow the [verification checklist](references/verify.md) and repository commands. Recheck the final diff for contract inputs, naming, explicit mapping, test ownership and unintended changes. For UI, inspect the rendered result in the correct worktree and follow current build asset rules. Distinguish mocks from integration evidence. Rerun affected checks after revisions.

Keep the index untouched unless staging or commits are requested. Proposed commits do not authorize staging, committing, pushing, publishing a PR or posting comments. Follow repository preflight and user model preferences where applicable. Update notes only as requested or required. Apply authorized cleanup rules after a verified draft update and retain reports.

Report observable results, checks actually run, deviations, unverified areas and blockers. Verify delegated results before claiming success. Keep updates concise unless a walkthrough is requested.

---

Adapted from [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills). See the [MIT license](LICENSE.superpowers). No separate Superpowers installation is required.

---
name: dicoding-design
description: Explore technical approaches and write a Dicoding design spec for a feature or refactor. Use dicoding-writing-plans for PR splits and task lists.
---

# Design

## Project context

Use the language requested by the user. Treat “Vault” as the project notes folder identified by the user or repository instructions. Use available project standards, examples, and review notes. If a source is unavailable, identify what could not be verified. Honor repository requirements and keep private notes outside public artifacts. The bundled upstream texts are methodological references. Follow the scope and authorization rules in this skill.

## Focused review before handoff

For a saved spec with substantive changes to behavior, architecture, shared contracts, PR boundaries, persistence or tests, follow the [focused review procedure](references/focused-review.md) after drafting and self-review. When permitted, explicitly dispatch one fresh read-only design reviewer for both steps of that procedure. Capture the independent approach and its assumptions before sharing the proposal. Keep that first response intact. For each changed or withdrawn recommendation require new evidence and its effect on a real caller in the comparison. Use [the helper](scripts/focused_review.py) to validate the final document, current target base and relevant local inputs before handoff. Apply the [reuse rules](references/focused-review.md#reuse-and-changes) to prior reviews. Deliver available work and disclose pending review. Honor explicit user overrides.

Skip for discussion, isolated wording edits and small routine work. Reuse a valid review of unchanged decisions when the base and requirements still match. Do not duplicate a builder check or automatically start the next stage.

## Method and boundaries

Read [brainstorming](references/upstream/brainstorming.md) from Look Before You Ask through The Written Design and the [builder check](references/upstream/builder-check-prompt.md). Apply exploration, comparison, playback, sizing and design review. For authorized independent work see [parallel agents](references/upstream/dispatching-parallel-agents.md). Even a short discussion needs a complete design.

Use only the upstream sections relevant to the current stage. Local instructions govern scope, presentation, storage and authorization. Upstream references do not automatically trigger other skills, scripts, servers, worktrees, approvals, staging, commits, publication or cleanup. Preserve upstream documents in full. Compare changes against local adaptations and retest when updating them.

Check available evidence and existing decisions before asking questions. Distinguish business requirements, visible behavior and implementation choices. A layout alone does not determine storage. Resolve routine details using project conventions. Ask only about material gaps that affect the requested work. Keep authorization separate from design decisions.

## Establish the constraints

Read the requirements summary or original card and latest decisions. For exploration only, report findings and evidence limits without committing to a solution or coding.

- Identify checkout and base. Read AGENTS.md, docs/README.md, applicable guidelines, project standards and relevant review lessons across features. Check PRD, Basecamp comments and relevant design frames. Trace one or two close implementations with tests from input to result.
- Separate merged contracts, other PR proposals and assumptions. Link source lines or review comments. Explain what can be reused and where it stops fitting.
- When authorized and useful, assign independent read-only investigations with clear questions, sources and evidence requirements. Cross-check conclusions. Investigate directly for small tasks or when delegation is unavailable.

## Decide what needs discussion

This filter takes precedence over upstream prompts to present options or request approval for routine design choices, including in interactive mode. Keep explicit approval requirements for actions separate.

1. **Use settled answers.** Take business rules from current requirements and confirmed decisions. For engineering defaults, check current repository guidelines, project standards, the review index and comparable implementations. Use previous preflight findings as leads. Verify them against the current code and later human feedback. A past approval does not establish a requirement.
2. **Try the simplest viable design first.** Walk through a success and a failure. Before adding a guard, query optimization, extra state or lock, identify a concrete failure or cost the existing approach leaves uncovered. Check constraints, existing writers and deployment assumptions. Keep protections needed for correctness even when a failure is rare.
3. **Decide routine details independently.** If one option fits the evidence best, use it. Mention a consequential default briefly where it affects behavior. Skip option menus for settled details. Compare alternatives in chat when requested.
4. **Ask only what changes the outcome.** Bring one unresolved trade-off at a time when viable approaches differ materially and the user's priorities determine the answer. If a missing or contradictory requirement changes behavior, identify the missing rule and draft the question for its owner. Send it externally only when authorized. Continue independent work. Respect delegated technical choices.

For a real trade-off, show the problem, compare options on the same input, explain the failure and cost, then recommend one. A design can need zero, one or several decisions.

Label options by outcome and allow free-form replies, deferral or requests for examples. Silence is not approval. Hold only dependent work. When nothing needs a decision, summarize directly. Keep product questions with their owners.

Teach conversationally in chat. Use neutral prose in the spec. Select visuals for relationships or trace values through a decision. Verify facts in the checkout. Keep comparison cells short.

## Record decisions once

For requested designs, write `spec.md` in the task notes. Link requirements and cover context, intent, boundaries, failures to prevent, cross-PR rules, alternatives, status, rationale, sample data, failure paths and implementation freedom. Identify sources and avoid copying the whole brief. Put settled rules in the flow or constraints. Reserve decision sections for consequential trade-offs and their rationale. Omit empty sections and scale length to the change. Provide a noninteractive draft when requested.

The spec must stand alone. Show minimum input, automatic defaults, later edits, and failure consequences. On revision check permitted roadmaps and plans for decisions missing from the spec. Keep proposed choices distinct from approved product rules. Reconcile examples and open questions within scope. Report outstanding discrepancies elsewhere.

When a screen shows whether an action is allowed, name the domain rule that both the read and write paths use. Show how the UI receives the decision and what the server rechecks against current data when the user acts. Keep display values separate from the decision. Carry this contract across PR boundaries even when the screen ships later.

Add a PR-specific spec only for a complex local decision. For small choices record the rationale in the plan. Preserve the notes structure. Keep discussion-only answers in chat. Do not write a spec into the application repository or commit automatically.

## Review

Read the [discussion guide](references/brainstorming.md) and [spec checklist](references/spec-check.md) for substantive designs. For authorized parallel work follow [parallel guidance](references/parallel.md). Trace success and a boundary failure, showing who owns each rule, what persists and what remains unchanged. For each proposed branch, identify a real trigger and who can produce it. Check what would prove each outcome at its owner. Identify contracts engineers need to share. Proceed to planning only within the requested scope.

---

Adapted from [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills). See the [MIT license](LICENSE.superpowers). No separate Superpowers installation is required.

---
name: dicoding-design
description: Explore technical approaches and write a Dicoding design spec for a feature or refactor. Use dicoding-writing-plans for PR splits and task lists.
---

# Design

## Project context

Use the language requested by the user. Treat “Vault” as the project notes folder identified by the user or repository instructions. Use available project standards, examples, and review notes. If a source is unavailable, identify what could not be verified. Honor repository requirements and keep private notes outside public artifacts. The bundled upstream texts are methodological references. Follow the scope and authorization rules in this skill.

## Method and boundaries

Read [brainstorming](references/upstream/brainstorming.md) from Look Before You Ask through The Written Design and the [builder check](references/upstream/builder-check-prompt.md). Apply exploration, comparison, playback, sizing and design review. For authorized independent work see [parallel agents](references/upstream/dispatching-parallel-agents.md). Even a short discussion needs a complete design.

Use only the upstream sections relevant to the current stage. Local instructions govern scope, presentation, storage and authorization. Upstream references do not automatically trigger other skills, scripts, servers, worktrees, approvals, staging, commits, publication or cleanup. Preserve upstream documents in full. Compare changes against local adaptations and retest when updating them.

Check available evidence and existing decisions before asking questions. Distinguish business requirements, visible behavior and implementation choices. A layout alone does not determine storage. Resolve routine details using project conventions. Ask only about material gaps that affect the requested work. Keep authorization separate from design decisions.

## Establish the constraints

Read the requirements summary or original card and latest decisions. For exploration only, report findings and evidence limits without committing to a solution or coding.

- Identify checkout and base. Read AGENTS.md, docs/README.md, applicable guidelines, project standards and relevant review lessons across features. Check PRD, Basecamp comments and relevant design frames. Trace one or two close implementations with tests from input to result.
- Separate merged contracts, other PR proposals and assumptions. Link source lines or review comments. Explain what can be reused and where it stops fitting.
- When authorized and useful, assign independent read-only investigations with clear questions, sources and evidence requirements. Cross-check conclusions. Investigate directly for small tasks or when delegation is unavailable.

## Discuss material decisions

Present one issue at a time in interactive discussions. Explain the problem first, compare feasible approaches on the same concrete example, show consequences and recommend one. Include the existing pattern when viable. Describe failure behavior, cost and what would change the recommendation.

Discuss a choice only when multiple viable paths remain, the consequences matter, no clear winner exists and user preference is decisive. Apply this to ownership of rules and transaction boundaries. Do not reopen decisions already settled by evidence. If the user delegates a choice, decide and give the reason.

Label options by outcome and allow free-form replies, deferral or requests for examples. Silence is not approval. Hold only dependent work. When nothing needs a decision, summarize directly. Keep product questions with their owners.

Teach conversationally in chat. Use neutral prose in the spec. Select visuals for relationships or trace values through a decision. Verify facts in the checkout. Keep comparison cells short.

## Record decisions once

For requested designs, write `spec.md` in the task notes. Link requirements and cover context, intent, boundaries, failures to prevent, cross-PR rules, alternatives, status, rationale, sample data, failure paths and implementation freedom. Identify sources and avoid copying the whole brief. Aim for a four-to-seven-minute read. Provide a noninteractive draft when requested.

The spec must stand alone. Show minimum input, automatic defaults, later edits, and failure consequences. On revision check permitted roadmaps and plans for decisions missing from the spec. Keep proposed choices distinct from approved product rules. Reconcile examples and open questions within scope. Report outstanding discrepancies elsewhere.

Add a PR-specific spec only for a complex local decision. For small choices record the rationale in the plan. Preserve the notes structure. Keep discussion-only answers in chat. Do not write a spec into the application repository or commit automatically.

## Review

Read the [discussion guide](references/brainstorming.md) and [spec checklist](references/spec-check.md) for substantive designs. For authorized parallel work follow [parallel guidance](references/parallel.md). Trace success and a boundary failure, showing who owns each rule, what persists and what remains unchanged. Identify contracts engineers need to share. Proceed to planning only within the requested scope.

---

Adapted from [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills). See the [MIT license](LICENSE.superpowers). No separate Superpowers installation is required.

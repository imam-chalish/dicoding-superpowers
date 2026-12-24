---
name: dicoding-guided-review-light
description: Default Dicoding guided review for understanding a finished PR or local implementation. Use for “guided review”, “jelasin hasil implementasi”, or “pahami flow PR”. Explain the whole change in one concise response with connected code excerpts. Reserve the original dicoding-guided-review for explicit deep, step-by-step sessions.
---

# Guided Review Light

Help the author explain how the change works. Stay read-only and answer in the user's language. Keep the flow complete, select code carefully, and explain it briefly. Aim for a 5–10 minute read on a large PR and much less on a small one.

## Establish the scope quietly

- Check repository instructions, applicable guidelines and review lessons. Confirm the PR head and actual base (parent for stacked work). Inspect changes from the merge base. For local work include relevant staged, unstaged and untracked files. Separate unrelated edits.
- Map the whole change to user outcomes, including meaningful alternate paths. Trace callers, state owners, handlers, transformations and persistence using actual source. Use requirements and tests to clarify behavior. Identify existing dependencies and the boundary of this PR.
- This is a learning session. Skip repeat audits, preflight, test runs and readiness checklists unless requested. Briefly flag a concrete issue if it changes the explanation. Never infer verification from a test's presence. If source is inaccessible, identify the missing evidence instead of inventing code.

## Teach the complete flow in one response

When a plan is available, compare it with the final diff and any later revisions. Briefly flag significant differences in behavior, ownership or contracts before tracing the flow. Cite the reason when known and label uncertainty. Skip unchanged details. If the user already studied the earlier revision, focus on the delta unless they request a full walkthrough.

1. Start with the outcome, initial state and data source. Orient the reader with a small structure map using actual names and responsibilities. Point to the best entry point.
2. Build understanding incrementally in the same response. Carry the result of one action into the next. Use commit links for navigation when helpful, even if one flow spans multiple commits. Follow one concrete example through the user's actions or a backend operation. Prefer fixtures. Label illustrated values. Organize by execution order across layers, never commit or file order. Adapt to the layer actually changed.
3. At each meaningful transition, show a short verbatim excerpt with file and line link. Keep the glue visible, such as which callback connects a child to its parent, or which repository maps a domain result to a write. Use separate excerpts for separate locations. Preserve the distinction between real code and illustrative snapshots.
4. Explain what changed, what stayed the same and what runs next. Use before/after values where helpful. Show when temporary state becomes durable and how success or rejection affects it. Explain important design choices at the point they solve a problem.
5. Cover remaining paths briefly. Explain shared mechanisms once and refer back when another action reuses them. Include an assertion only when it clarifies surprising behavior. Skip routine syntax, boilerplate and helper internals unless needed for the decision.
6. End with the key relationship the author should remember. No forced pause, quiz, or session-by-session progression. On follow-up, deepen just the requested part without restarting.

For example, when an item moves, follow its ID from the click through the list callback to the parent draft, then show the submitted order and the saved result. Explain the reorder algorithm only if it affects correctness or the user asks.

## Optional learning after the walkthrough

By default, append a compact Fundamental Map to a completed PR walkthrough. Connect one to three concrete decisions to transferable concepts and recommend one starting point with a reason. Omit it for narrow follow-ups or a requested format that excludes it. Keep the walkthrough complete. Do not start a lesson or quiz. When the learner asks to continue with fundamentals, use $guided-fundamental if available, carrying over the selected case and source references.

---
name: dicoding-guided-review
description: Guide a human through a PR or local diff one scenario at a time using actual code and tests. Use when the reader wants to understand and critique an implementation together, including another author's PR. Keep standalone audits, automated preflight, implementation and planning in their own workflows.
---

# Guided human review

Use the reader's language. Stay in chat and read-only. Never edit, stage, publish, or post findings as part of this walkthrough. Run only appropriate, isolated checks. Respect requests to pause or change depth.

## Build the review map

- Confirm the requested checkout and base. For stacked work use the parent. Inspect committed changes from the merge base, staged and unstaged changes, and relevant untracked files. Separate unrelated local edits. State any uncertainty about scope.
- Read project instructions, applicable guidelines and available review lessons. Use the implementation plan for order and coverage. Treat the actual diff, callers and tests as evidence of behavior. Flag discrepancies with requirements. If no plan exists, group by user outcome.
- Track every changed file and meaningful hunk internally, including tests and docs. Split shared files across tasks by behavior. Mark scanned, discussed and pending portions separately. Recheck changed hunks on resume.
- Open with the outcome and scope boundary, then a compact map of tasks and what deserves attention. Depth means time to spend reading. Reserve deep review for business decisions, unfamiliar patterns, integrity and permissions. Scan routine wiring and getters quickly.

## Walk through one task

Start the first task immediately unless asked for an overview only. For a large task take one coherent scenario per turn. Follow one real input from a fixture or test through the decision to the observable result. State the expected outcome first. Change one value to show the failure boundary.

- Show short verbatim excerpts with file and line links. Label illustrative data and proposed alternatives. Use a small before/after, branch diagram or matrix where it saves the reader from tracking state mentally.
- Explain what the block does, why this approach fits, and what the human should challenge. Combine related blocks. Skip basic syntax unless asked. Compare an established implementation when a choice is debatable. Check explicit guidelines before proposing extra abstractions.
- Pair the decision with an assertion that would catch a plausible mistake. Distinguish what the test proves from mocked, unimplemented or unverified behavior. Report commands actually run separately from earlier results.
- Surface concrete risks with impact and the smallest correction. Separate defects, open product questions and optional refinements. Flag urgent risks immediately even if their task is later.

End with the key review judgment and the next pending task. Wait for the reader. Answer follow-ups within the current scenario and resume on request. Avoid quizzes and repeated summaries. After the last task, reconcile coverage with the diff and report remaining decisions, gaps and verification limits. Never imply human approval.

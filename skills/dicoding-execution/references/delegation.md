## When to Use

```dot
digraph when_to_use {
    "Multiple failures?" [shape=diamond];
    "Are they independent?" [shape=diamond];
    "Single agent investigates all" [shape=box];
    "One agent per problem domain" [shape=box];
    "Can they work in parallel?" [shape=diamond];
    "Sequential agents" [shape=box];
    "Parallel dispatch" [shape=box];

    "Multiple failures?" -> "Are they independent?" [label="yes"];
    "Are they independent?" -> "Single agent investigates all" [label="no - related"];
    "Are they independent?" -> "Can they work in parallel?" [label="yes"];
    "Can they work in parallel?" -> "Parallel dispatch" [label="yes"];
    "Can they work in parallel?" -> "Sequential agents" [label="no - shared state"];
}
```

**Use when:**
- 3+ test files failing with different root causes
- Multiple subsystems broken independently
- Each problem can be understood without context from others
- No shared state between investigations

**Don't use when:**
- Failures are related (fix one might fix others)
- Need to understand full system state
- Agents would interfere with each other

## When NOT to Use

**Related failures:** Fixing one might fix others - investigate together first
**Need full context:** Understanding requires seeing entire system
**Exploratory debugging:** You don't know what's broken yet
**Shared state:** Agents would interfere (editing same files, using same resources)


Delegate only when authorized. Give each agent one question, file boundaries, sources and a format for reporting evidence. Keep exploration read-only. Settle shared contracts first. Cross-check findings, report conflicting sources and integrate centrally. Avoid concurrent operations that compete for a database, worktree or bundle.

## Implementation handoff

Keep related changes with one implementer. When authorized and useful, provide context, spec, full task, constraints, baseline, file ownership and expected evidence. Never delegate staging, commits, publishing or cleanup. Follow the repository preflight process.

### 2. Handle the report

Implementer subagents report one of four statuses. Handle each appropriately:

- DONE — review the diff and verify test evidence.
- DONE_WITH_CONCERNS — investigate the integration impact.
- NEEDS_CONTEXT — provide the missing contract before continuing.
- BLOCKED — check dependencies and take over where possible. Avoid reassigning without new information.

Follow the [independent review procedure](verify.md#independent-implementation-review). Share the solution with design reviewers only after receiving their independent approach. Verify findings before revising. Review final integration without duplicating preflight.

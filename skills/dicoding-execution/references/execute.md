# Implementation cycle

Record the baseline, including user changes and new files. Check the task against the spec, scope and prerequisite contracts. Use a session checklist. The tests below are illustrative.

## Work the steps

For new behavior, follow the steps in RED-GREEN
order under the TDD procedure below. A test
step's code is written first and run first. Watching it fail is a step,
not a formality — a test that passes before the implementation exists is
a finding about the test.

Every step that runs a command has an `Expected:` line. Run the command,
read its output, and compare. Three outcomes:

- **Matches.** Next step.
- **The code is wrong.** Use [debugging](debugging.md). Find the
  cause; never patch the symptom to make the step's output match.

- **Incorrect plan.** For routine technical deviations, use the smallest solution consistent with the spec. Record the task, finding, reason and downstream impact. Raise business or scope changes with the user and continue independent work.

## Evidence per task

Record commands, exit status, key results and verification limits. Confirm test discovery. Compare actual and expected results. Review unstaged and untracked changes separately from user work.

1. Spec compliance. Look for missing rules and out-of-scope additions. Trace an input through to an observable test result, including failure.
2. Code quality. Check repository patterns, mappings, rule ownership, regressions and test quality. Rerun affected checks after fixes.

For refactors or regression tests where behavior is already correct, start from a passing baseline. Preserve existing work. Never discard code to force a failing test. Report unrelated failures separately. Use repository commands and suites.

## Red-Green-Refactor

```dot
digraph tdd_cycle {
    rankdir=LR;
    red [label="RED\nWrite failing test", shape=box, style=filled, fillcolor="#ffcccc"];
    verify_red [label="Verify fails\ncorrectly", shape=diamond];
    green [label="GREEN\nMinimal code", shape=box, style=filled, fillcolor="#ccffcc"];
    verify_green [label="Verify passes\nAll green", shape=diamond];
    refactor [label="REFACTOR\nClean up", shape=box, style=filled, fillcolor="#ccccff"];
    next [label="Next", shape=ellipse];

    red -> verify_red;
    verify_red -> green [label="yes"];
    verify_red -> red [label="wrong\nfailure"];
    green -> verify_green;
    verify_green -> refactor [label="yes"];
    verify_green -> green [label="no"];
    refactor -> verify_green [label="stay\ngreen"];
    refactor -> next [label="reviewed, no further edits"];
    next -> red;
}
```

### RED - Write Failing Test

Write one minimal test showing what should happen.

<Good>
```typescript
test('retries failed operations 3 times', async () => {
  let attempts = 0;
  const operation = () => {
    attempts++;
    if (attempts < 3) throw new Error('fail');
    return 'success';
  };

  const result = await retryOperation(operation);

  expect(result).toBe('success');
  expect(attempts).toBe(3);
});
```
Clear name, tests real behavior, one thing
</Good>

<Bad>
```typescript
test('retry works', async () => {
  const mock = jest.fn()
    .mockRejectedValueOnce(new Error())
    .mockRejectedValueOnce(new Error())
    .mockResolvedValueOnce('success');
  await retryOperation(mock);
  expect(mock).toHaveBeenCalledTimes(3);
});
```
Vague name, tests mock not code
</Bad>

**Requirements:**
- One behavior
- Clear name
- Real code (no mocks unless unavoidable)

### Verify RED - Watch It Fail

**MANDATORY. Never skip.**

```bash
<repository test command>
```

Confirm:
- Test fails (not errors)
- Failure message is expected
- Fails because feature missing (not typos)

**Test passes?** You're testing existing behavior. Fix test.

**Test errors?** Fix error, re-run until it fails correctly.

### GREEN - Minimal Code

Write simplest code to pass the test.

<Good>
```typescript
async function retryOperation<T>(fn: () => Promise<T>): Promise<T> {
  for (let i = 0; i < 3; i++) {
    try {
      return await fn();
    } catch (e) {
      if (i === 2) throw e;
    }
  }
  throw new Error('unreachable');
}
```
Just enough to pass
</Good>

<Bad>
```typescript
async function retryOperation<T>(
  fn: () => Promise<T>,
  options?: {
    maxRetries?: number;
    backoff?: 'linear' | 'exponential';
    onRetry?: (attempt: number) => void;
  }
): Promise<T> {
  // YAGNI
}
```
Over-engineered
</Bad>

Don't add features, refactor other code, or "improve" beyond the test.

### Verify GREEN - Watch It Pass

**MANDATORY.**

```bash
<repository test command>
```

Confirm:
- Test passes
- Other tests still pass
- Output pristine (no errors, warnings)

### REFACTOR - Clean Up

Read the changed behavior from its caller while the inputs and expected result are fresh. Look for duplicated rules, confusing names, nested conditions and helpers that only forward arguments. Compare manual checks and loops with the closest matching repository pattern. Reuse examples already found during implementation.

Choose the clearest version that preserves the result and failure behavior. For example, a uniqueness rule may work for required IDs. When new records can share a null ID, verify that case and the error for a repeated saved ID before switching. Keep the existing solution if the alternative adds complexity.

Make routine improvements directly within this behavior. Rerun affected tests after edits and resolve regressions before moving on. Keep this check internal and reserve independent review for the combined implementation.

### Repeat

Next failing test for next feature.

Write implementation plans for an engineer who has not seen this codebase or this spec. Assume they write idiomatic code in the project's language once they know the exact interface and the exact test, and that they will make a reasonable choice wherever the plan leaves one open. What they cannot know is what you decided: which files, which names and signatures, which values from the spec, which tests prove each task. Document those. Give them the whole plan as bite-sized tasks. DRY. YAGNI. TDD. Propose reviewable commit boundaries only.
## File Structure

Before defining tasks, map out which files will be created or modified and what each one is responsible for. Treat the map as a proposal the implementer can challenge against the current checkout.

Compare the proposed tree with a working sibling, including imports, exports, tests and supporting files. For each new contract identify its producer and consumers. Include needed files even if a parent already has a similar file. Omit unused scaffolding.

For example, when the local standard scopes types by consumer, a dialog and its hook can share `edit-dialog.types.ts` while the page and several components share `orders.types.ts`. A private hook detail can stay local. Check the actual rule and nearby use before deciding. For a server change, trace the equivalent request through validation, business rules and persistence to avoid duplicating an existing owner.

- Design units with clear boundaries and well-defined interfaces. Each file should have one clear responsibility.
- You reason best about code you can hold in context at once, and your edits are more reliable when files are focused. Prefer smaller, focused files over large ones that do too much.
- Files that change together should live together. Split by responsibility, not by technical layer.
- In existing codebases, follow established patterns. If the codebase uses large files, don't unilaterally restructure - but if a file you're modifying has grown unwieldy, including a split in the plan is reasonable.

This structure informs the task decomposition. Each task should produce self-contained changes that make sense independently.

## Task Right-Sizing

Keep task sizing inside the agreed PR scope. Group setup, configuration, scaffolding and documentation with the behavior they support. Give each task a verifiable outcome and its own test cycle where useful. If mapping the work exposes a material risk or dependency, revisit the [roadmap split](../SKILL.md#split-from-the-reviewers-perspective) before proposing a separate PR.

## Step Granularity

**Each step is one action with a checkable result:**
- "Write the failing test" - step
- "Run it to make sure it fails" - step
- "Implement the minimal code to make the test pass" - step
- "Run the tests and make sure they pass" - step

- "Inspect the diff and propose a commit boundary" - step

## Opening the PR plan

State the goal, scope, base and reference revision, spec link, architecture, stack, dependencies and open decisions.

## Complexity analysis

Use these questions internally before mapping files. Select risks based on observed behavior rather than assuming a particular solution.

- **Flow and ownership.** Trace a value from source to result. Identify rule owners, state changes and failure boundaries.
- **UI interactions.** Check initialization, edits, cancellation, confirmation, failure and recovery. Consider stable identity, keyboard access and focus when items move.
- **Pending operations.** Simulate overlapping actions, late responses, retries and cancellation. Identify which result remains valid and who prevents stale writes.
- **Contracts and integration.** Compare types and values on both sides. Check missing, empty and invalid inputs, compatibility and partial failure.
- **Review size.** Map difficult areas to files, tests and commit boundaries. Split only when each slice can be reviewed and verified independently.

Before handing off, choose one easily missed scenario. Check that the plan identifies the owner, observable result and proof. Keep a small read-only change small. A single query and static list may need only a file map and sample result.

## Change preview

Open with a neutral summary of the proposed diff. Prioritize purpose, file structure, concrete values, changed behavior and important failures. Avoid tutorials and repeated descriptions.

Choose the view that answers the question. Vary the format as needed and combine related tasks.

| Question | Useful view |
|---|---|
| What does the object contain? | Nested value tree |
| How does input become output? | Caller and return value |
| What changes on save? | Before and after diff |
| Who rejects the action? | Branches and consequences |
| What does the user see? | Wireframe or state comparison |

### Select details by change type

- **Domain.** Show values inside each VO, one example per item type, enum cases and serialized values, rule ownership and rejection outcomes.
- **Database.** For new tables show all columns, types, nullability, defaults, primary and foreign keys, indexes and constraints. Include example rows. For existing tables highlight changed columns and affected data.
- **Web.** Connect the payload to identity sources, callers, decisions, persistence mappings and success or error responses.
- **UI.** Show how an action changes state and what the user sees. For complex edits, follow one example through confirmation, cancellation, save and recovery as relevant. Distinguish persisted values, editable drafts, temporary dialog state and values derived from them. For example, applying a selection may update a preview while the saved list stays unchanged until Save succeeds. Use a short comparison when it helps. A simple action may need only one sentence.
- **Integration and refactoring.** Compare old and new contracts, affected callers and behavior that must stay unchanged.

Use examples from current task sources or label illustrative data. Show how the same values move across layers. Distinguish proposed code from verified excerpts.

### Moving to execution

Link to actual implementation step headings. Keep risks, dependencies and open decisions visible. Under each testable outcome, use collapsed Obsidian callouts for detailed contracts, TDD steps, assertions and commands. Preserve all Superpowers checks and the Dicoding audit.

## Review Focus

[Up to five input classes or failure modes the spec implies but no task's
tests exercise that are most likely to bite a person using this software
— one line each, naming the input or condition and the behavior a
reasonable person would expect, most likely first. The spec is a vision
document: it says what the software must do, not everything it will
meet, and its silence on an input is not permission for that input to
break the program. Write the list here, once, with the spec in front of
you. Then, for each line, add the test that pins it to the task that
owns the code, in that task's own step style.]
## Task Structure

````markdown
### Task N — [Testable outcome]

**Files:**
- Create: `exact/path/to/file.py`
- Modify: `exact/path/to/existing.py`
- Test: `tests/exact/path/to/test.py`

**Interfaces:**
- Consumes: [what this task uses from earlier tasks — exact signatures]
- Produces: [what later tasks rely on — exact function names, parameter
  and return types. A task's implementer sees only their own task; this
  block is how they learn the names and types neighboring tasks use.]

- [ ] **Step 1: Write the failing test**

```python
def test_specific_behavior():
    result = function(input)
    assert result == expected
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/path/test.py::test_name -v`
Expected: FAIL with "function not defined"

- [ ] **Step 3: Implement `function(input: InputType) -> ResultType` in `exact/path/to/file.py`**

One line on the approach when the signature and the test leave a choice
(which library call, which data structure); a code block only for an
algorithm they do not determine.

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/path/test.py::test_name -v`
Expected: PASS


- [ ] **Step 5 — Check the diff and propose the files for this commit. Leave Git untouched.**
````

Use the requested output language. Replace Python examples with the actual repository stack and commands. For refactors start from passing tests and demonstrate unchanged behavior. Use repeatable manual evidence when automated tests are unavailable. Leave planned steps unchecked.

## What a Step Contains

A step is done when the implementer can write exactly one reasonable thing
from it. That is the whole requirement: unambiguous, not complete. Each kind
of step carries what makes it unambiguous and nothing more:

- **A test step:** the test's name and its assertions, as code, with the
  spec's exact values in them.
- **A code step:** the exact signature (name, parameters, return type), the
  file it lives in, and the specific values the spec pins. The implementer
  writes the body. A body appears only for an algorithm the signature and
  tests do not determine, or for exact copy the spec fixes.
- **A verification step:** the command to run and the output that means it
  passed.
- **A reference to another task:** that task's Interfaces block says what
  to use; the plan does not repeat that task's code.

A plan is the set of decisions the implementer cannot make alone. A plan
longer than the code it describes has written the code instead. Lines that
decide nothing ("TBD", "handle edge cases", "add appropriate validation",
"write tests for the above", a type or function no task defines) are the
opposite failure, and the self-review catches both.

## Self-Review

After writing the complete plan, look at the spec with fresh eyes and check the plan against it. This is a checklist you run yourself — not a subagent dispatch.

**1. Spec coverage:** Skim each section/requirement in the spec. Can you point to a task that implements it? List any gaps.

**2. Step scan:** Every step must let the implementer write exactly one reasonable thing, and no step may carry more than that: a line that decides nothing is a gap, a function body the signature and tests already determine is a transcript. Fix both.

**3. Type consistency:** Do the types, method signatures, and property names you used in later tasks match what you defined in earlier tasks? A function called `clearLayers()` in Task 3 but `clearFullLayers()` in Task 7 is a bug.

**4. Review Focus:** For each input class or failure mode the spec implies, is there a task whose tests exercise it? Up to five uncovered ones most likely to bite a person go in the Review Focus section, and each line there gets its test added to the owning task. An empty section means you checked and found none, not that you skipped the check.

**5. Proportion:** Compare the plan's length to the spec's. A plan several times longer than the spec it implements is a transcript of the program, not a plan. If code blocks are most of the document, replace bodies with signatures, test names and assertions, and check that each step is still unambiguous.

If you find issues, fix them inline. No need to re-review — just fix and move on. If you find a spec requirement with no task, add the task.

**6. Recheck PR boundaries.** Compare the file map, contracts and tests against the main review question. Ensure the PR stands without later changes. Update order, bases, dependencies and evidence in requested documents when the split changes. If the roadmap is outside scope, report the recommendation only.

**7. Dicoding audit.** Run the [main skill audit](../SKILL.md#dicoding-audit). Match each Review Focus case to its test owner and avoid repeating proven scenarios in the handoff.

## Execution handoff

Link the necessary plan and spec. Name the first ready task, blocking contracts and whether sequential work or independent investigation is appropriate. Stop at planning for plan-only requests. If execution is also requested, continue authorized clear work. Leave the Git index untouched during planning.

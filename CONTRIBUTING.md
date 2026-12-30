# Contributing

Keep each skill independently installable. Put workflow changes in the skill or its local references. Preserve upstream documents and their license. When updating an upstream snapshot, record its revision and review the differences.

## Check a change

1. Validate the edited skill with the Codex skill creator validator when available. Check that the directory name matches the frontmatter name and the launcher invokes that skill.
2. Install the skill in a temporary environment and try a small example with synthetic data.
3. Check the expected behavior below. Report which scenarios you ran and any limitations.
4. Inspect the diff for credentials, private links, personal paths, generated files, and unrelated changes.

| Scenario | Expected behavior |
| --- | --- |
| Start a requirements discussion | Explain one topic in chat and leave files untouched |
| A brief already settles a decision | Record the source without asking the user to decide again |
| Plan a read-only page | Avoid unnecessary mutation flows and form state |
| Plan an editable list | Identify who owns edits, failed saves, and stale responses |
| Plan a dialog with its own hook | Compare a sibling, name the owner of shared props and avoid unused companion files |
| Execute a plan that duplicates a guard already enforced upstream | Verify the real caller and boundary test, preserve the rejection and omit the duplicate check |
| Review a passing UI with a raw text element | Check the applicable rule and changed JSX, including new files, even with a separate design reviewer |
| Execute a single PR | Respect scope and distinguish tests run from checks proposed |
| Review a change to list ordering | Trace one move, check the assertion and pause before the next task |

Use examples that transfer across projects. Avoid embedding the answer to a specific internal task in shared instructions.

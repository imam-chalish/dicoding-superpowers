# Dicoding Superpowers

Seven agent skills for taking a feature from a product brief to a verified pull request. Each stage can run independently. You decide when to move from discussion to design, planning, and code.

| Skill | Use it when | Result |
| --- | --- | --- |
| [Understanding](skills/dicoding-understanding/SKILL.md) | The request is still unclear | A guided discussion, followed by an optional requirements summary |
| [Design](skills/dicoding-design/SKILL.md) | The goal is clear but the approach is open | A spec with decisions, trade-offs, and failure cases |
| [Writing plans](skills/dicoding-writing-plans/SKILL.md) | The design needs reviewable PRs | A roadmap and a concise preview of each requested PR |
| [Execution](skills/dicoding-execution/SKILL.md) | One PR is ready to implement | A scoped diff, verification results, and remaining gaps |
| [Guided review light](skills/dicoding-guided-review-light/SKILL.md) | You want the whole implementation flow | One concise walkthrough with connected code excerpts |
| [Guided review](skills/dicoding-guided-review/SKILL.md) | You want to read a diff together | A review map and one scenario at a time |
| [Guided fundamental](skills/guided-fundamental/SKILL.md) | You want to understand why a decision works in any project | One connected lesson, with practice on request |

## Install for Codex

Run these commands in Bash on Linux or macOS. They link the seven skills into your user skills directory and leave existing installations untouched. Keep the clone in place while using the links.

```bash
git clone https://github.com/imam-chalish/dicoding-superpowers.git
cd dicoding-superpowers
mkdir -p "$HOME/.agents/skills"
for src in "$PWD"/skills/dicoding-* "$PWD"/skills/guided-fundamental; do
  dest="$HOME/.agents/skills/${src##*/}"
  if [ -e "$dest" ] || [ -L "$dest" ]; then
    echo "Skipping existing $dest"
    continue
  fi
  ln -s "$src" "$dest"
done
```

Start a new Codex session and invoke a skill by name. To install one skill manually, copy its entire directory, including references and license, into your skills directory.

Implementation defaults to local commits by verified behavior. Say “do not commit” to keep changes in Local Changes. Push and publication need separate authorization. Planning and guided reviews leave Git untouched.

## Try a task

Use these prompts separately. Replace the example with your own feature.

```text
$dicoding-understanding Read the attached brief for a reading list.
Explain the user goal first. Discuss one topic at a time. Stay in chat.

Summarize the agreed requirements in notes/reading-list/understanding.md.

$dicoding-design Compare ways to keep the list ordered when two people edit it.
Write the decisions in notes/reading-list/spec.md.

$dicoding-writing-plans Propose small PRs and detail only the first one.
Show the file changes, data shapes, and expected behavior before the checklist.

$dicoding-execution Implement PR 01 only. Run the relevant tests.
Commit each verified behavior locally with its tests. Report plan changes and checks. Do not push.

$dicoding-guided-review-light Explain the whole PR in one pass using a concrete example.

$guided-fundamental Explain why reordering a draft can accidentally change the original list.

$dicoding-guided-review Walk me through PR 01. Show the overview and first task, then pause.
```

## How decisions work

The agent applies settled requirements and project conventions directly. A spec can have no open choices. When a trade-off depends on your priorities, the agent explains one concrete case and recommends an option. Ask for a deeper comparison whenever you want one.

Plans place each change with the first PR that needs it. Execution looks for existing solutions across the repository and checks real callers before changing behavior. Every change gets a self-review. When permitted, a functional reviewer checks the complete diff after all tasks in a PR implementation plan, new feature or major refactor are done, even for low-risk work. Standalone fixes and responses to review comments get independent review when they carry material regression risk. For consequential design changes, a separate reviewer derives a minimal approach from the base before comparing it with the diff. The coordinator reconciles trade-offs and verifies the final change. Repository preflight remains a separate step.

## Focused review

For substantive written designs, roadmaps and PR plans, the author requests one independent design reviewer to propose an approach from requirements and base code first, then compare it with the draft. The author verifies each recommendation and records the outcome in a local `.reviews/<document>.json` next to the document. Keep these records private. See the [procedure](skills/dicoding-writing-plans/references/focused-review.md).

With Python 3, check a planning handoff from this clone using the appropriate stage (`design`, `roadmap` or `plan`).

```bash
python3 skills/dicoding-writing-plans/scripts/focused_review.py validate plan "/path/to/pr/plan.md" \
  --repo "/path/to/application" --base origin/main --input "/path/to/spec.md"
```

Use the actual target ref, including the parent branch for stacked PRs. Repeat `--input` for each local prerequisite or omit it if none apply. Workflow v3 keeps the independent approach intact. For each recommendation the reviewer changes or withdraws, record the new evidence and its effect on a caller. Use `after.revisions: []` when all recommendations stand. Legacy reviews need both steps before reuse. A changed document, base, input set or unresolved finding returns a nonzero exit code.

Planning maps files to their consumers using the current guidelines and a working sibling. Execution checks that map independently before coding, fixes routine technical mismatches and flags unresolved changes to agreed behavior. The functional reviewer checks explicit rules against the actual patch even when a design reviewer joins. Unrelated base changes need only a documented impact check. A new material decision during coding gets a focused design review before dependent work. Keep the final review of the integrated change. The design and planning skills share the same standalone helper. It checks local records and cannot verify reviewer identity or reasoning.

During implementation, check each changed branch against real inputs and each changed assertion against the behavior its test names. When moving tests, trace the old cases to equivalent checks. From the application root, run the execution skill's `scripts/check_changes.py --base <PR-parent>` with Python 3. Add `--previous <prior-PR-head>` to also find tests removed between revisions. The [review locations](skills/dicoding-execution/references/verify.md#change-checks) guide inspection. UI checks flag inline contracts, raw text elements, icon imports and styling. Unresolved locations fail the check. Fix violations or provide [individual evidence](skills/dicoding-execution/references/verify.md#change-checks) for justified exceptions. The scan cannot decide reachability or equivalent coverage.

For a risky rule or a test being replaced, verify the intended assertion against a plausible mistake. Reuse a matching failing run or use [check_regression.py](skills/dicoding-execution/references/verify.md#verify-a-regression) with an isolated copy and a focused test command. It distinguishes an expected assertion failure from a missed regression or an inconclusive run.

## Configure project context

Point the agent to your repository instructions, project notes, and review lessons. Supply the brief, design frames, and discussion links or authorized local exports. These skills do not include credentials or grant access to external services.

A typical notes folder looks like this.

```text
notes/reading-list/
├── understanding.md
├── spec.md
├── plan.md
└── pr/
    └── 01-list/
        └── plan.md
```

All seven skills and their supporting references are written in English. The skills follow your preferred language for conversations and generated documents.

For a blind planning exercise, specify the allowed sources and base revision. Keep the completed solution and its reviews out of the planning context. Compare the result only after the plan is complete.

## Maintain the skills

Run `git pull --ff-only` in the clone to update linked skills. Review incoming changes before using them. To uninstall, remove only the symbolic links created during installation.

See [Contributing](CONTRIBUTING.md) for checks and example scenarios.

## Attribution

This independent adaptation uses [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills). Each skill includes the upstream MIT license and selected reference documents. No separate Superpowers installation is required. See [NOTICE.md](NOTICE.md).

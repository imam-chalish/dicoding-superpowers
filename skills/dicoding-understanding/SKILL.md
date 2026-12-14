---
name: dicoding-understanding
description: Explore a Dicoding task, user needs, acceptance criteria and scope from briefs, Basecamp, and design discussions before choosing a solution.
---

# Understanding

## Project context

Use the language requested by the user. Treat “Vault” as the project notes folder identified by the user or repository instructions. Use available project standards, examples, and review notes. If a source is unavailable, identify what could not be verified. Honor repository requirements and keep private notes outside public artifacts. The bundled upstream texts are methodological references. Follow the scope and authorization rules in this skill.

## Method and boundaries

Use Look Before You Ask, Your First Message and Play It Back from [brainstorming](references/upstream/brainstorming.md). Limit the work to goals, context, examples and shared understanding. Avoid repeated questions or a fixed response length.

Use only the upstream sections relevant to the current stage. Local instructions govern scope, presentation, storage and authorization. Upstream references do not automatically trigger other skills, scripts, servers, worktrees, approvals, staging, commits, publication or cleanup. Preserve upstream documents in full. Compare changes against local adaptations and retest when updating them.

Check available evidence and existing decisions before asking questions. Distinguish business requirements, visible behavior and implementation choices. A layout alone does not determine storage. Resolve routine details using project conventions. Ask only about material gaps that affect the requested work. Keep authorization separate from design decisions.

## Start in chat

Requests to start, resume or understand a task default to progressive discussion, even when an existing summary is present. Leave Markdown untouched during exploration. Honor explicit requests to write a document immediately.

- Start with who benefits, what they can do and why it matters. Use one concrete example and show the boundary of the task.
- Cover one topic at a time in interactive mode. Follow the user's questions through the main flow, business rules, edge cases and dependencies. Read broadly but present only the relevant part.
- Leave room for a response. Offer a next topic or another example when helpful. Avoid routine approvals and asking users to guess team policy.
- On “continue”, resume at the next topic. Skip the introduction. A request to explain everything calls for a complete chat response. It does not by itself authorize writing files.

Stay with business evidence. Avoid implementation guidelines, architecture, classes, schemas, PR splits and coding. For blind exercises use only the allowed source package and exclude examples that reveal an earlier solution.

## Read primary sources

Match the card title, ID and context. Locate the original PRD, card copy, grooming notes and related discussions in the project notes. Read tables in DOCX files. Prefer live sources when accessible. Distinguish archived copies from current comments actually read.

Check relevant Figma frames, revisions and team decisions. Connect related user stories to expected conditions and impact. Treat previous plans as leads. Cite the relevant story, section, frame or comment near each claim.

Separate explicit requirements, discussion outcomes, tentative conclusions and unresolved questions. Show both consequences of a conflict using the same example. Explain why missing information matters. Continue with independent topics.

## Make the outcome concrete

Use conversational language in chat. In the summary use neutral prose. Follow one person or object from the initial state through an action to its outcome. Define business terms on first use. Show a failure or boundary case that changes the outcome. Separate what different roles can see. Label illustrative data.

Identify work owned by this card, dependencies on other teams and exclusions. Express key rules as observable acceptance examples. Answer narrow follow-ups directly.

## Close the discussion

When the user closes the understanding stage or asks for a saved summary, create or update `understanding.md` in the correct task folder with source links. A short section may suffice for small changes. Honor discussion-only requests and preserve personal notes and original sources.

Privately check users, motivation, current behavior, desired outcome, boundaries and failure cases. Resolve ambiguous terms with one scenario and two potential outcomes. Aim for a two-to-four-minute summary without a transcript.

---

Adapted from [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills). See the [MIT license](LICENSE.superpowers). No separate Superpowers installation is required.

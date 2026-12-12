---
name: setup
description: Use /setup, "run setup" or "remember my preferences" to save prompt-only, end-to-end or step-by-step defaults. Exclude one-off requests, credentials and tool installation.
---

# Set up your workflow

**Read once, ask only what is missing, then save the agreed changes.** Follow
[workspace preferences](../../contracts/workspace-preferences.md). If the host
has no slash commands, accept the same request in ordinary language.

## Start with the current choices

From the workspace root, use installed Python 3.11+ and the standard library.

```bash
python3 -B .agents/scripts/workspace_preferences.py show
```

Add `--project <project-id>` after the command for a named project only.
For a different root, place `--root <absolute-workspace>` before `show` or
`set`. Use the contract's native-file fallback on unsupported systems. If safe
writes are unavailable, keep choices in chat and say they were not saved.
Invalid data needs repair, never a reset. Do not install tools or start a job.

For returning users, summarize saved choices and ask only what should change.
For first use, offer two questions together, with skip, free text and keep-current
options. Skip any question the user already answered.

1. **How should I work?** Offer the three choices below.
2. **Where should I remember this?** Recommend this workspace, or one named project.

| Choice | What the user can expect | Helper option |
| --- | --- | --- |
| **Prompts only** (recommended first) | Get paste-ready prompts, references in order and separate settings in chat. Keep existing approval preferences for later. | `prompt-only` |
| **End to end** | Let the agent choose passing creative results and carry the authorized work through delivery. Stop for required permissions or unresolved decisions. | `end-to-end` |
| **Review each step** | See one recommendation at each creative stage and approve or revise it before dependent work starts. | `step-by-step` |

Let the user finish here. Offer optional refinements only when relevant, in
small batches. Review depth, speed, model suggestions, output detail, language,
tone, style, aspect and safe custom defaults are independent. A request for
strict checks alone leaves creative approval unchanged. Never infer consent to
generate, spend, change models, publish or use private material from a preset.

## Save only the requested changes

Show scope and effects. Confirm unless the user already authorized these exact
changes. Accepting displayed defaults counts. Silence and skipping do not.
Use the latest scoped `revision` from `show`, including `absent` for a new file.

```bash
python3 -B .agents/scripts/workspace_preferences.py set \
  --workflow step-by-step --expected-revision <revision-or-absent> --confirm
```

For individual settings or several changes at once, use a single `--patch`
instead of `--workflow`, for example `--patch '{"execution_mode":"prompt_only","generation_priority":"fast"}'`.
Encode values as data, never as shell instructions. Use `null` to inherit again,
including for a single custom key. Keep the same project scope on every call.
On a revision conflict or lock, re-read and reconcile without forcing a write.
Read back with `show`, report only the saved changes and flag any discrepancy.

A one-task instruction changes no files. A generic generation request conflicting
with saved prompts-only needs clarification. A clear agent-mode override applies
only to that task. Existing briefs, required checks and submission recovery
still apply. Setup never tests provider access or changes credentials.

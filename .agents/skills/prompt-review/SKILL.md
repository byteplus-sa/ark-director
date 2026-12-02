---
name: prompt-review
description: Review BytePlus prompts with hash-bound checklist evidence when explicitly requested or review_mode is strict. Skip routine default-mode preflight and generated-media review.
---

# Prompt Review

A detailed quality gate for strict mode or explicit prompt-review requests.
Read `review_mode` independently of `approval_mode` in `project.md`; absent means
`default` for new actions, and invalid values block the action. In default mode,
do not load checklist references or create a report merely because a prompt
was authored, revised or is about to be submitted. The caller performs minimal
inline intent, capability, hash, binding, approval, rights and generation consent preflight,
then sanity-checks the actual output. Explicit required rules still require
real matching evidence in any mode. A provided failing, stale or incomplete
report cannot be ignored; never fabricate a pass.

The detailed workflow below applies only after that trigger. The main agent
writes and reviews prompts against the
repo's skill best practices, then fixes any issues found. Sub-agent prompt review
is optional and requires an explicit user request for the project or specific
generation. A general prompt-review request or parallel-production policy does
not authorize delegation. Preserve that choice across revisions within its
authorized scope; do not extend it to unrelated projects or generations.

## Core concept

```
Main agent writes/updates prompts
  → identify each prompt's type (Seedance 2.5, Seed Audio, Seedream, etc.)
  → load the universal items from references/review-checklists.md and the
    matching checklist file it indexes
  → review inline, or delegate only within an explicit user-requested scope
  → record structured findings (issues by severity with suggested fixes)
  → main agent applies fixes to the prompt files
  → re-review only the changed prompts if any fixes were applied
```

## When to trigger

- In strict review mode, after writing or updating a BytePlus prompt and before
  submitting it (Seedance, Seed Audio, Seedream).
- When the user asks to review, check, QA, validate, or lint prompts.
- When explicit required-rule evidence is needed, review those actual rules.
- In strict mode, after revising a prompt based on generated output feedback.

Do not trigger for:
- Routine generation in default review mode, including ordinary prompt revisions.
- Media review (project work reviews in Studio, or the pre-Studio `showcase-html`
  canvas; ad-hoc files may use `showcase-html --quick`).
- Manifest or scene definition edits (those are production metadata, not prompts).
- Prompts that have already been frozen as prompt snapshots unless the user explicitly
  asks to re-review a frozen snapshot.

## Creative-quality comparisons

For requested skill evaluation or alternative-draft assessment, read
[Creative Quality](references/creative-quality.md). Use brief-specific semantic
rubrics and evidence-backed blind comparisons. This offline assessment is
separate from production approval and does not require provider submission.

## Explicit review input

Collect `prompt_type`, `model`, `operation`, `language`, `requested_axes`,
`may_change`, `must_preserve`, and `request_sha256` alongside the complete prompt,
ordered reference roles/hashes, and capability evidence. For a narrative, ad,
micro-drama, music-video or showcase shot, collect the observable event and its acceptance check, any selected `shot_plan` or historical exemption, the confirmed project axes from
`directorial_axes` or the `locked` block with their sources, and any scene
override. The request hash covers
the semantic submitted request, not just its prompt. Missing review input or request
evidence leaves a production review `incomplete`; request it from the caller.
Filename/content inference is a draft-only fallback with an explicit warning.

For character performances, collect the plan or equivalent inline input and
follow [Performance direction](../../contracts/performance-direction.md):
`acting.plan_bound`, plus `fight.readable_exchange` for staged fights. Missing
material input is incomplete; the contract defines exemptions and severity.

For moving-image work, check compact premise, early sound/editorial intent and
project-specific criteria under [Production policy](../../contracts/production-policy.md).
Return material gaps without reopening settled edits. Review source fidelity and
readability, not burst, coverage or cadence quotas. Speech is not an energy ceiling;
actual take/final-edit playback and listening remain separate from prompt approval.

For the same request, use generation rules for generate, 2.5 edit rules for a
2.5 edit, legacy VFX rules for a supported 2.0 edit, and extension rules for
extend. Language and named-axis checklists are additive only when applicable.
A localized change contract overrides generic preservation heuristics for items
under `may_change`; keep all `must_preserve` items unchanged.

## Prompt type detection

Use explicit input first; filenames below are fallback hints, not authority:

| Prompt type | File prefix | Checklist file (`references/`) |
|---|---|---|
| Seedance 2.5 video | `prompt_sNN_shNNN_tNN_vNN.md` | `checklist-seedance-25.md` |
| Seedance 2.0 video (4K/Fast/Mini) | `prompt_sNN_shNNN_tNN_vNN.md` | `checklist-seedance-legacy.md` |
| Seedance 2.5 edit, object swap, recast or restyle | explicit model + operation | `checklist-seedance-edits.md` (plus the 2.5 reference items) |
| Seedance VFX (video-to-video edit, legacy path) | `prompt_sNN_shNNN_tNN_vNN.md` | `checklist-seedance-legacy.md` |
| Seedance Filipino dialogue | `prompt_sNN_shNNN_tNN_vNN.md` | `checklist-seedance-25.md` + `checklist-audio-dialogue.md` |
| Seedance music video | `prompt_sNN_shNNN_tNN_vNN.md` (song-driven) | `checklist-seedance-25.md` + `checklist-music-ugc.md` |
| Seed Audio (dialogue/music/SFX/ambience) | `prompt_dlg_*`, `prompt_mus_*`, `prompt_sfx_*`, `prompt_amb_*`, `prompt_mix_*` | `checklist-audio-dialogue.md` |
| Seedream image, screen UI or brand/title card | `prompt_concept_*`, `prompt_screen_*`, `prompt_card_*` | `checklist-seedream.md` |
| Seedream storyboard | `prompt_sNN_kf*` (multi-panel) | `checklist-seedream.md` |
| Seedream character sheet or outfit variant, location, prop | `prompt_char_*`, `prompt_loc_*`, `prompt_prop_*` | `checklist-seedream-elements.md` |
| UGC hooks and scripts | Stage 1 drafts | `checklist-music-ugc.md` |

Deterministic HTML-entrypoint screens, cards, posters, product layouts, and
overlays have no generation prompt and stay outside this table. Review only a
generative image layer inside a hybrid; the deterministic result uses
exact-copy, font, layout, dimension, alpha, provenance, and visible-design QA
instead.

After a review, any edit to the prompt, a parameter or a reference changes the
hashes. If the request was written but not registered, rewrite it with
`prepare_request.py --write --replace-unregistered`, then re-review inline against
the new `request_sha256`; never reuse the old review. A review written after a
submission must say so, and is used only to adopt that submitted job.

Each checklist names its source skill as a provenance label only — this skill
never loads a sibling; checklists are always read from this skill's own
`references/` folder.

When a prompt could match multiple types (e.g., a Seedance 2.5 prompt with Filipino
dialogue), stack the checklists — the reviewer checks all applicable sections.

UGC intermediate outputs (hooks, scripts) are reviewed at **Stage 1** (before
composition into a final Seedance prompt). The final composed Seedance prompt is
reviewed at **Stage 2** against the Seedance 2.5 + Universal checklists. UGC
compliance audit runs **before Stage 1** — if it returns CRITICAL, stop the pipeline.

## Workflow

### Step 1 — Collect prompts to review

Gather all prompt files that were written or updated in the current session. These are
the files with the `prompt_` prefix that sit beside their media asset. Read each file
to get its full text.

If reviewing prompts that have not yet been saved to files (drafted inline in
`shot.md` or `scene.md`), extract the prompt text from the manifest's `prompt:` field
or inline working copy. Before production submission, freeze the accepted text
as its immutable `prompt_*.md` snapshot so the calling orchestrator can reference
it from the shot manifest (`prompt_file`; pre-Studio canvas: `promptFile`).

For Seedance prompts, the author first runs the
[author self-check](references/author-self-check.md). It covers the most
frequent findings, such as descriptor drift, raw/baked state, camera end times,
shot density, invented prop text, counts, hands and speech timing, and usually
saves a re-review round.

### Step 2 — Detect prompt type and load checklist

For each prompt:
1. Resolve its explicit model, operation, prompt type, and requested axes; use
   the table only for a warned draft fallback.
2. Read the matching checklist file listed in
   [Review checklists](references/review-checklists.md).
3. Also apply the universal items in that index (they apply to all prompts).

### Step 3 — Review inline or use explicitly requested delegation

Review inline by default. Use a sub-agent only when the user explicitly asks for
prompt review with a sub-agent for this project or specific generation. Both
review execution methods use the same inputs, checklists, findings format, and hash-bound
review record. The reviewer uses:
- The full text and explicit review input for each prompt being reviewed.
- The request hash, change contract, reference evidence, and applicable rule IDs.
- The applicable checklist file(s) and the universal items from
  `references/review-checklists.md`.
- Clear instructions on what to check and how to report.

**Batching strategy for explicitly requested sub-agent review:**
- All prompts of the same type → one sub-agent reviews them all in one pass.
- Prompts of different types → spawn one sub-agent per type, run in parallel.
- Respect the host's available concurrency limit, with at most 5 sub-agents.

**Delegation mechanisms (host-agnostic):**

- **OpenCode CLI (non-interactive):**
  `opencode run -m <review-model> "<worker prompt>"`
  Pass the prompt text and checklist inline. Capture stdout for findings.
  (`<review-model>` is the host's configured sub-agent model, not a hard-coded ID.)

- **Host Task / sub-agent tool:**
  Delegate each review batch as a separate task with the prompt text and checklist
  embedded in the task prompt.

- **Default inline review / unavailable delegation:**
  The main agent runs the review using the same checklist and findings format.
  If requested delegation is unavailable, disclose that the review ran inline;
  do not claim a sub-agent reviewed it.

### Step 4 — Review template

Use this template for the inline review record or, when explicitly requested,
the sub-agent's task prompt. Replace the bracketed placeholders with actual content.

```text
You are a prompt quality reviewer for BytePlus generative AI models.
Your job is to review prompt(s) against a specific checklist of best practices
and return structured findings. You do NOT fix the prompts — you only identify
issues and suggest fixes.

## Review input and request identity
prompt_type: <explicit type>
model: <resolved model>
operation: <generate/edit/extend>
language: <requested language>
requested_axes: <named axes>
request_sha256: <canonical request hash>
required_rule_ids: <IDs supplied by caller>
reference_evidence: <ordered paths, hashes, roles, and approvals>
shot_plan: <scene shot plan, or the recorded static_reason / exemption>
performance_plan: <current source path/hash, beat IDs, intentions, triggers, listener tasks and critical criteria; or applicability reason>
fight_plan: <participant/prop state and exchange ledger when applicable>
project_axes: <confirmed camera, lens, lighting, pacing and energy axes with sources, and any scene override>

## Change contract (may change / must preserve)

- MAY CHANGE: <list from the user's request, e.g. "spoken language + lip sync">
- MUST PRESERVE: <list, e.g. "character identity, environment, timing, camera">

## Prompts to review

### Prompt 1: <filename or identifier>
<full prompt text>

### Prompt 2: <filename or identifier>
<full prompt text>

## Review checklist

<paste the severity guide, the universal items and the applicable checklist file(s) here>

## Your task

For each prompt, go through every item in the checklist. For each item:
1. Determine if the prompt satisfies the requirement.
2. If it does not, record a finding.

Return a machine-readable review record, then optional human-readable details:

{
  "schema_version": 1,
  "request_sha256": "<same request hash>",
  "reviewer_status": "complete",
  "checks": [
    {"rule_id": "revision.declared_delta", "status": "pass",
     "evidence": "<specific preserved locks and permitted change checked>"}
  ]
}

Use one check per required rule ID. Status is pass, fail, or not_applicable.
Every not_applicable result needs a concrete applicability reason. Missing
inputs, unchecked required rules, or unusable reviewer output mean incomplete.
For failures include severity, applicability, exact evidence, and suggested fix
in the human-readable details. Do not invent evidence from missing assets.

Report any human-readable findings in this format:

### Review Findings

#### Prompt: <filename or identifier>

**PASS** — no issues found.

OR

**ISSUES FOUND:**

1. [CRITICAL] <Checklist item name>
   - Problem: <what is wrong>
   - Evidence: <quote the relevant part of the prompt>
   - Suggested fix: <specific, actionable fix>

2. [MAJOR] <Checklist item name>
   - Problem: <what is wrong>
   - Evidence: <quote the relevant part of the prompt>
   - Suggested fix: <specific, actionable fix>

3. [MINOR] <Checklist item name>
   - Problem: <what is wrong>
   - Evidence: <quote the relevant part of the prompt>
   - Suggested fix: <specific, actionable fix>

Severity follows the guide in the checklist index; an item that names its
own severity overrides the MAJOR default.

## Rules
- Check every item in the checklist. Do not skip items.
- Quote the exact text from the prompt as evidence.
- Suggested fixes must be specific and actionable — not "improve the prompt".
- If a checklist item does not apply to this prompt type, note "N/A" and move on.
- Do not rewrite the prompt. Only identify issues and suggest fixes.
- Be precise and honest. Do not invent problems that don't exist.
- If the prompt passes all items, say so clearly.
- An item listed under MAY CHANGE is a deliberate instruction — do NOT flag it
  as "modifying the subject" or "not preserving the source". Only flag:
  (a) a breakage of something under MUST PRESERVE, or (b) a real quality defect
  in how the changed thing is described (missing guards, missing numeric
  anchors, missing language reinforcement, ambiguity).
```

### Step 5 — Receive and triage findings

If an explicitly requested sub-agent returns an empty, truncated, or
content-free result (or findings without a complete hash-bound record per prompt),
record `reviewer_status: incomplete` and retry the same batch once (max 1 retry).
If the retry is still unusable, run the review inline against the same
checklists. If evidence is still missing, retain incomplete status and block
submission; never treat an empty sub-agent result as passed.

For findings from either execution method:

1. **Read all findings** for each prompt.
2. **Triage by severity:**
   - CRITICAL issues — must fix before any generation task is submitted.
   - MAJOR issues — must resolve before submission. A user-requested creative
     change requires a new applicability decision and review, not a fake pass.
   - MINOR issues — fix opportunistically; surface to the user.
3. **Deduplicate** — if multiple sub-agents found the same issue (e.g., a universal
   principle violation), merge into one finding.
4. **Cross-check** — if a finding flags something that you believe is actually
   correct, verify against the skill file before dismissing.

### Step 6 — Apply fixes

The main agent applies fixes directly to the prompt files:

1. For each finding to be fixed, edit the prompt file with the suggested fix.
2. Preserve the prompt's structure and formatting conventions.
3. Do not rewrite the entire prompt — apply only the targeted fix.
4. After applying fixes, note what was changed.

Record each complete review with
`uv run python .agents/skills/prompt-review/scripts/record_review.py --project projects/<p> --request requests/request_<asset>.json --input <reviewer-output|-> --required-rule <id> ... --write`.
It extracts the JSON block, checks the request hash and required rules, and
writes `reviews/review_<asset>.json`. For a text-only request with no request
file, pass `--request-sha256 <hash> --asset <id>` instead.

### Step 7 — Re-review changed prompts (if any fixes were applied)

If any CRITICAL or MAJOR fixes were applied, re-review the changed prompts:
- Review the updated prompt inline using the same checklist. Use a sub-agent
  only if the explicit user request still covers this project or generation.
- Confirm the fixed issues are resolved and no new issues were introduced.
- If new issues appear, fix and re-review again (maximum 2 re-review rounds).
- If issues persist after 2 rounds, surface to the user for a decision.

### Step 8 — Report to the user

Summarize the review results:

```text
## Prompt Review Complete

### Reviewed
- <prompt file> — <prompt type> — <PASS | N issues fixed>

### Findings summary
- CRITICAL: <count> (all fixed)
- MAJOR: <count> (all fixed)
- MINOR: <count> (<fixed count> fixed, <remaining count> remaining)

### Changes made
- <prompt file>: <what was changed and why>

### Remaining issues (if any)
- <prompt file>: <issue> — <reason not fixed>

### Ready for generation
- <prompt file> — READY
- <prompt file> — BLOCKED (<reason>)
```

## Multi-prompt review

When reviewing multiple prompts (e.g., all prompts for a scene's shots):

1. Group prompts by type.
2. Review each group inline by default. Only for explicitly requested sub-agent
   review, delegate one batch per type within the host's concurrency limit.
3. Review all prompts of each type against the shared checklist in one pass.
4. Collect all findings, deduplicate, and apply fixes.
5. Re-review only the prompts that had CRITICAL or MAJOR fixes applied.

## Universal directing principles

Always record applicable `acting.plan_bound` and `fight.readable_exchange`
checks even when the caller omitted them. These are semantic checks under the
performance contract, not an automated acting-quality classifier.

The workspace policy owner is the tracked production contract, with stable
rule IDs in `../../contracts/rules.json`. The bundled checklist provides
modality-specific review guidance, not a competing source of workspace policy.
Its source metadata is `references/rule-provenance.json`; bundle integrity
validation detects unreviewed checklist changes.

Check declared applicability before applying a heuristic: narrative shots need
observable events and intent, and any selected shot plan
(`shot.plan_bound`, `shot.variety`, `shot.axis_carry`); static character sheets, location plates, UI,
product references, music beds, SFX, and ambience do not need a story obstacle.
Static assets need composition and visible-consistency checks. Prefer positive
observable direction; concise technical exclusions and explicit preservation
constraints are permitted. Supported parameters are checked against the selected
tool/mode, and exact screen text remains an output-QA requirement.

Video prompt-craft rules carry their own IDs so a failure is recorded, not just
mentioned: `prompt.positive_direction`, `prompt.parameters_in_request`,
`prompt.exact_counts`, `prompt.hand_frame_side`, `video.text_free`,
`dialogue.speech_budget`, `audio.native_route`, `seedance.draft_promotion`,
`board.animatic_review_only` and, for Filipino lines,
`dialogue.filipino_register`. Add a check for each one that applies, even when
the caller did not list it as required. Record `fail` for a CRITICAL or MAJOR
finding, which blocks the request; a MINOR finding records `pass` with the
note in its evidence and the human-readable details.

## Element completeness review

In addition to checking prompt quality, the reviewer **must** review the
complete set of prompts for a scene or project against the **Element
identification checklist** in AGENTS.md. This is a separate pass from the
per-prompt quality review — it checks whether the plan or prompt set is
*missing* elements that should exist, not whether existing prompts are
well-written.

### How to run the element completeness pass

When reviewing a set of prompts, collect these additional inputs:

1. The beat structure / scene description for each shot.
2. The full Elements table from the project's `project.md` or plan (if
   available).

The reviewer walks every beat of every scene/shot and checks whether every
required visible element has a corresponding reference. Incidental objects
do not automatically require a sheet, and generated native sound does not
require a separate library asset. Canonical inputs may be unresolved during
draft breakdown; dependent production submission requires their evidence:

| Check | What to look for |
|---|---|
| On-camera characters | Do recurring or identity-critical on-camera characters have approved canonical references, while incidental people use approved descriptors? For screen-only callers, lock the visible call UI and describe moving callers/dialogue in text; do not attach character sheets as static screen content. |
| Locations / settings | Do recurring or geography-critical spaces have approved canonical location references? Incidental settings may use scene-level direction or keyframes; a distinct transitional or screen-only setting alone does not require a location sheet. |
| Props (held/operated) | Do branded, recurring, story-critical objects and scene-variant wearables have an approved `prop_` reference? Incidental objects may remain text-only; always-worn outfit items stay in the character sheet. Is independently relevant packaging accounted for? |
| Screen / UI surfaces | Does every phone screen, laptop screen, tablet, monitor, signage, or text-heavy surface that shows specific content have a `screen_` reference? |
| Brand / title cards | Does every ad/scene that needs a brand end card, lower third, or logo plate have a `card_` image defined? |
| Audio assets | Does every explicitly separate or reusable audio asset have a defined source? Native full-soundscape generation does not require separate sound-bed assets. |
| Costume variants | If a character wears a different outfit in different scenes, is a full-outfit variant a derivative character sheet linked to its parent hash, and is a scene-only wearable a separate prop sheet? |

### Reporting element findings

```text
### Element Completeness Review

#### Missing elements
1. [CRITICAL] <Element description> — appears in <ad/scene> beat <timestamp>
   but a required canonical reference is missing; fidelity cannot be verified.
   Suggested action: Generate a <char_/loc_/prop_/screen_/card_> reference.

2. [MAJOR] <Element description> — referenced in <ad/scene> but not in the
   Elements table. May need a dedicated sheet.

#### Element coverage
- Characters: <count> defined, <count> referenced, <list any gaps>
- Locations: <count> defined, <count> referenced, <list any gaps>
- Props: <count> defined, <count> referenced, <list any gaps>
- Screen UIs: <count> defined, <count> referenced, <list any gaps>
- Title cards: <count> defined, <count> referenced, <list any gaps>
- Audio assets: <count> defined, <count> referenced, <list any gaps>
```

### Severity for element findings

- **CRITICAL:** A required identity/product/text reference is absent from a
  production request, preventing its fidelity requirements from being checked.
  Resolve the required input before dependent submission.
- **MAJOR:** An explicitly required production input is insufficiently defined
  to check its requested quality or continuity. Incidental people/settings and
  native sound do not become missing-reference findings solely from visibility.
- **MINOR:** An element could enhance the production but isn't strictly
  required (e.g. ambient SFX library for a quiet scene).

## Reference files

[Review checklists](references/review-checklists.md) is the index: universal
items, the severity guide and a table of the per-type checklist files. Load the
index and only the checklist files the prompt type needs.

## Compose with other skills

- After a production prompt passes, return its snapshot path, request hash,
  reference bindings and review result to the caller. The caller must update the
  manifests and run the stage-exit checks in the
  [production policy](../../contracts/production-policy.md) before submission
  and again after generated media arrives (pre-Studio canvas projects regenerate
  the `showcase-html` canvas). `--quick` remains limited to ad-hoc files.
- For end-to-end production coordination, `film-production` is the production manager.
- This skill is called by the main agent during prompt-writing work; it does not call
  generation tools itself.

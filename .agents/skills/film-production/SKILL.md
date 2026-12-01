---
name: film-production
description: Orchestrate an AI-assisted film, commercial, music video, or narrative production across brief, development, canon, storyboard, audio, shot generation, review, assembly, and delivery while maintaining one HyperFrames Studio project through every stage. Use when a request spans multiple scenes or modalities, asks to create or continue a film project, requires coordination between deterministic HTML-entrypoint graphics, Seedream, Seed Audio, Seedance, HyperFrames, or FFmpeg, or needs the next safe production step rather than a single prompt. Do not use for an isolated image, audio, video, or editing request that one specialist skill can complete independently.
---

# Film Production

Manage one coherent production run while keeping specialist skills modular. Read
the project's `project.md` and existing manifests first, inspect the existing
project before creating anything, and advance only as far as the available
evidence and mode-authorized decisions permit.

The workspace `AGENTS.md` and the
[production policy](../../contracts/production-policy.md) own approval modes,
Studio commands, stage gates, prompt review, registration and submission
recovery. This skill owns the sequencing: which stage comes next, which
specialist runs it, and which production defaults make the result better.

## Core operating model

- Act as the single manager communicating with the user.
- Treat project files and manifests as production memory; do not rely on chat
  history alone.
- Keep the project's HyperFrames Studio project (`projects/<project>/studio/`)
  in step with the manifests through `studio_project.py` for every stage
  review and handoff. A project with a `showcase.json` is a pre-Studio canvas
  project and keeps its canvas checkpoint instead.
- Delegate modality work to the narrowest applicable specialist skill. Read
  `review_mode` independently of `approval_mode`: default uses minimal inline
  preflight and actual output sanity, without full checklists or mandatory
  prompt-review reports. Strict or explicitly requested prompt review runs
  inline unless the user explicitly asks for a sub-agent review.
- Prefer a deterministic workflow when the next action is known. Use agentic
  judgment for creative choices, contradiction resolution, and review.
- Provider success is `review`, never approval. A poll timeout resumes the
  recorded task; it never triggers a second submission.
- Never silently replace user writing, approved canon, selected variants, or
  unrelated project state.

## Start or resume a run

1. Resolve the project directory. Search before creating a project, scene,
   element, shot, or same-purpose artifact.
2. Read `project.md`, `handoff.md` when present, `task_ids.json`,
   `studio/stages.json` (`showcase.json` for a pre-Studio canvas project),
   relevant element, scene and shot manifests, prompt snapshots, and the latest
   review decisions. Manifests and the registry win over `handoff.md`. A new
   Studio project starts with `review_mode: default` and
   `approval_mode: approve_for_me` in `project.md`,
   `studio_project.py init <project>`, then
   `studio_project.py stage <project> start brief-development`.
3. **Never hand-write Studio state** (`stages.json`, `provenance.json`,
   storyboard frames, compositions, render records) or a `showcase.json`. A
   scaffold delegated to a sub-agent names the exact command and prohibits
   hand-authoring.
4. Determine the current stage from recorded artifacts and lifecycle states,
   not from filenames.
5. Identify contradictions, missing inputs, stale dependencies, pending provider
   tasks, and decision gates. Recheck the effective approval mode before each
   decision, and the review mode before each new action. An absent review mode
   defaults for new actions only; invalid values block, never relax the gate.
6. State the current stage, the next safe objective, required specialist
   skills, and any unresolved creative or rights decision.

Read [stage contracts](references/stage-contracts.md) for entry evidence,
required outputs and exit conditions, and
[handoff contracts](references/handoff-contracts.md) before moving an artifact
between modalities.

## Route specialist work

<!-- markdownlint-disable MD013 -->

| Production need | Primary skill |
| --- | --- |
| Brief intake, directorial defaults, audio route, look intent | `brief-intake` |
| Reference-led video adaptation or remake | `template-factory` uses direct source-video reference by default and storyboard on explicit request; verify rights and the complete input combination before supporting assets. Inspiration-only footage stays on the inspection path |
| Vertical episodic micro-drama | `micro-drama` (with a market writer such as `filipino-micro-drama`) |
| Scene writing or structural feedback | `scene-craft`; selected framework, preserving supplied writing |
| Character intentions, listening and performance beats | `acting-direction`; required for new or revised character-performance scenes |
| Seedance performance cue encoding | `seedance-acting-console`; consume the performance plan |
| Staged screen fights | `seedance-fight-choreography`; optional actor/prop state and readable exchanges |
| Camera, cuts and timing locked from a 3D blockout | `blender-to-seedance` |
| Character identity asset | `seedream-character-sheet` |
| Character sheet cleanup | `seedream-character-sheet-cleanup` |
| Authorized face or voice asset (`asset://` Virtual Portrait) | `seedance-virtual-portrait` |
| Location identity asset | `seedream-location-asset` |
| Prop or product identity asset (acquire an authorized real brand or product first) | `seedream-prop-asset` |
| Exact static typography, poster, title/end card, UI, product grid, price/CTA treatment, or transparent overlay | `html-graphic-render` |
| General image generation or edit | `seedream-prompt` or `seedream-edit` |
| Storyboard for planning and review | `seedream-storyboard` |
| Scene board record, annotated sheet, animatic and panel repair planning | `scene-board-sheet` |
| Scene geography and crowd blocking | `blocking-map` |
| Score, ambience, SFX or dialogue audio | `seed-audio-prompt` |
| Narrative audio commercial | `seed-audio-commercial` |
| Per-shot coverage, camera, lens intent and light for a scene | `seedance-shot-design` |
| Seedance video prompt for any selected exact model | `seedance-prompt` |
| Market-specific video dialogue (for example Filipino or Taglish) | The market's dialogue skill, such as `seedance-prompt-25-filipino`, with `seedance-prompt` |
| Footage-driven VFX prompt | `seedance-vfx-prompt` |
| End-to-end Seedance 2.0 VFX shot | `seedance-vfx-pipeline` |
| Model submission, polling, artifact access, speech-to-text | `ark-mcp` |
| Animated exact graphics or timed overlays | appropriate HyperFrames skill |
| Assembly, media transforms, captions, explicitly requested audio edits | appropriate HyperFrames or FFmpeg skill; the result is placed in Studio and rendered with `studio_project.py render` |
| Studio project, stage gates, review and selection | `studio_project.py` with the `hyperframes-studio` conventions; pre-Studio canvas projects use `showcase-html` |

<!-- markdownlint-enable MD013 -->

If the needed lifecycle role does not exist, keep the work at its current stage
and record the gap. Do not disguise a generic prompt as a completed production
department workflow.

## Production defaults

Read [production defaults](references/production-defaults.md) before the first
paid video submission and again at assembly. In short:

1. **Native Draft in both review modes.** Generate one image by default unless
   the user specifies a count; strict uses three-image sets. Every new
   Seedance 2.5 video uses boolean `draft: true` and `resolution: "480p"`.
   Select before promotion and
   re-check final audio; edit inputs only before a native Draft.
2. **Audio route from sound ownership.** Native generated audio is sufficient
   unchanged when supported, including wordless
   pieces. Exact supplied masters or explicitly controlled post sound use
   picture-only generation when supported; purposeful silence adds no bed.
   Conflicting ownership remains unresolved. Reject unwanted music through
   listening QA rather than muting requested clicks or room tone.
3. **Intent-led coverage for ads and TVCs.** Duration and coverage serve
   intended perception. Short sequences, repeated framing, equal durations,
   sustained holds, contrast and wow images are choices, not quotas.
4. **Storyboards plan; they are never bound** as Seedance references. Bind
   element references and write staging in the prompt.
5. **People in video inputs** (extension, video-to-video) need `asset://`
   Virtual Portrait identities; otherwise use short single passes and a
   blocking map.
6. **Text-free footage.** Overlays, end cards and any required labels are added
   in post; add a disclosure label only when the user, platform or brief requires one.
7. **Ungraded assembly** in original colours, exact-length intermediates, one
   final encode.
8. **Scoped fixes.** Finalization does not authorize audio edits. Report
   defects and obtain an explicit repair decision; use speech-to-text as word
   evidence and actual listening for audio quality.

## Run one stage at a time

For the active stage:

1. Record the stage objective and observable acceptance criteria.
2. Confirm every input path, selected variant, lifecycle state, and SHA-256.
3. Invoke only the specialists needed for that stage.
4. Persist exact prompts beside generated media and update the owning manifest.
   Deterministic static graphics persist their editable HTML entrypoint, local
   dependencies, input/font hashes, render record and PNG instead.
5. Inspect every actual output: images visibly, video temporally, audio by
   listening plus speech-to-text where words matter. Reject hard-gate failures
   and rank passing candidates against the brief's recorded criteria.
   Default mode retains short actual candidate/final sanity records needed by
   decision writers, not repeated checklist reports. Never fabricate listening,
   playback or approval; supplied failing or stale review evidence blocks.
6. Record the decision under the project's approval mode: an agent decision in
   `approve_for_me`, or a recommendation and the user's chat answer in
   `ask_for_approval`. Choose takes with `studio_project.py candidates`, a swap
   in Studio (or `place`), then `record-selection`.
7. Run `studio_project.py sync` after every material change and open the
   project in Studio for visual review of shot takes.
8. Exit with `studio_project.py stage <project> complete <stage-id>`; skip
   out-of-scope `storyboard-visual-plan` or `audio-preparation` with
   `stage <project> skip <stage-id> --reason TEXT`; reopen a completed stage
   when an upstream input changes. Update `handoff.md` at every exit.
9. Advance only when the stage exit contract is satisfied.

At the brief/development stage, run `brief-intake` before writing the brief's
required output. It proposes directing defaults derived from the idea, and the
brief must also record the audio route, the look intent (ungraded original
colours unless a look is requested), the on-screen copy that will be added in
post. Resolve the compact premise: intended audience response, what carries
attention and why the ending matters. Offer alternatives only when direction
is unresolved or requested, preserving settled work. Record early sound and
editorial intent (reveal, withhold, emphasize or sustain), and a small set of
project-specific artistic criteria for actual take and final-edit playback/
listening. Final cues follow the measured edit; no final audio asset is needed
at intake. Persist the
mode-authorized confirmed set as a `locked` block in `project.md`.

At scene breakdown, apply the
[performance contract](../../contracts/performance-direction.md). Run
`acting-direction` before coverage decisions for new or revised character
performances and store `## Performance plan` in the scene. Coordinate
`seedance-fight-choreography` when fighting is in scope. Reconcile readability
with shot design, then use `seedance-acting-console` to encode selected beats.
Require applicable `acting.plan_bound` and `fight.readable_exchange` checks
through `--required-rule` in both review modes. Default uses focused evidence,
not unrelated full checklists.
Actual playback/listening must establish critical performance beats before
take selection or promotion; a correct transcript is insufficient. At assembly,
verify that trims retain registration, response and intended performance state.
Preserve quiet holds and exact dialogue; no motion quota overrides the plan.

At the scene breakdown stage, run `seedance-shot-design` for every narrative,
ad, micro-drama, music-video or showcase scene before any shot prompt is
written, and store the plan in the scene file's `## Shot plan` section. The
plan stays `draft` until the scene's locations are approved, then is
revalidated before shot generation. An exempt scene records its
`static_reason`. The plan carries the project's confirmed camera, lens,
lighting, pacing and energy axes into the shot lines or records a scene
override. At shot generation, inspect each take against its plan: record
missing cuts, moves or light changes as defects; block only when a lock or
declared critical criterion fails, not merely because a shot has a turn label.
Body speed, amplitude, interruptions and recovery follow source intent and
plausibility with no universal burst cap. Speech allows kinetic coverage when
required delivery and performance remain readable; assess actor energy,
camera energy and edit rhythm separately.

## Approval gates

Approval modes, decision evidence and lock rules are defined once in the
production policy. The orchestration-specific rules are:

- Start and continue generation without a budget or cost-estimate prerequisite.
  Promote only selected drafts.
- A tie between passing candidates uses stable operation ID and
  variation-index order. Do not promote the least-bad output merely to advance.
- Rights, real-person likeness or voice consent, external delivery and
  publishing need their own scope in either mode. An approval to generate
  never approves its result.
- Record estimated and confirmed cost separately when known; missing estimates
  do not block production.

## Handle revisions

Write every revision as:

- **Locked decisions:** properties that must remain unchanged;
- **Requested delta:** the single intended change where practical;
- **Acceptance criteria:** observable evidence of success;
- **Known rejections:** previously rejected outcomes that must not return;
- **Invalidation scope:** dependent artifacts that return to `review` if inputs
  change.

After composition or performance is approved, offer a bounded edit or retake
for the observed defect. Audio surgery requires explicit scope, not merely a
finalization request.
Preserve rejected history and never overwrite source media.

## Finish the run

Report the stage reached, artifacts created or changed, Studio project path and
stage-exit evidence, review status, provider tasks still running, costs when
known, unresolved risks, and the next production decision. A production run is
complete only when its active stage exit contract is satisfied; the local film
is complete only after its inspected master has a mode-authorized final lock.
External delivery or publishing remains a separate action.

Submission recovery (register before submitting, record the task ID at once,
reconcile `submission_unknown`, never resubmit through a second transport)
follows `AGENTS.md` and the production policy.

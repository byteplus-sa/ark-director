# Execution

Mode reference for [Seed Genjutsu](../SKILL.md). The entrypoint's selected
scope and current workspace contracts take precedence over these recipes.
Internal mode links load guidance; they do not invoke another skill.

End-to-end pipeline for producing a Seedance VFX shot from a source clip
using the selected model. Keep explicit pins. The default remains regular
Seedance 2.5. Resolve duration, 4K delivery and variant-specific controls
through the [routing contract](../../../contracts/routing.md).
This mode combines the selected internal prompt guide with the connected
generation tools to produce a saved, manifested asset under the workspace's
`projects/<project>/` conventions. Seed Genjutsu owns this orchestration;
the internal guides are not independent skills or recursive invocations.

Resume the project's HyperFrames Studio project before the run. Keep the source
clip, exact prompt, references, before/after outputs, comparison render, QA,
task provenance and selection state together in the shot manifest. Run
`studio_project.py sync` after each material change and pass the Studio
stage-exit checks in the [production policy](../../../contracts/production-policy.md)
before reporting the shot stage complete. Pre-Studio canvas projects with `showcase.json`
keep the `showcase-html` canvas and its `--check --stage shot-generation`.

> **Version note**: This pipeline runs on **both** Seedance generations.
> **Default to Seedance 2.5** (`dreamina-seedance-2-5-260628`,
> `omni_reference_task_type=edit`) for full-duration edits — 2.5 preserves ~the
> source length, while **2.0's `edit_video` caps output at ~5s** in practice.
> Use 2.0 for Fast/Mini variants; for 4K output follow the 4K routing in
> `.agents/contracts/routing.md`. For 2.0 T2V/R2V prompts,
> use `seedance-prompt`.

Use this mode when the user wants to:
- **run a complete VFX shot** from source clip to saved output
- **submit a VFX edit** to Seedance and get the result back as a local file
- **produce a manifested, reproducible VFX asset** with `shot.md` + prompt file
- **swap one element, recast a whole clip or restyle it** (Object Swap, Motion
  Transfer or Restyle) through the same reviewed submission and delivery gates
- **produce batch variants** of one approved take for markets, talent or products

Do **not** use this mode when the user only wants to:
- write a VFX prompt without submitting (see [VFX edit](vfx-edit.md))
- generate text-to-video or image-to-video (see `seedance-prompt` for any selected exact model; execution follows the routing contract)
- generate standalone images or audio (use Seedream / Seed Audio skills).
  Default-on visual preparation is a dependent stage of an authorized
  character swap, restyle or motion transfer, not standalone image production.


## Input and output contract

Input: source footage, approved change contract, output path, selected model/mode, and generation authorization.

Output: a prepared operation, durable output, manifest, and technical/semantic review.

## Procedure and reference loading

Resolve inputs and preflight below first. Read submission before any provider call, delivery-and-manifest after acceptance, and shot-chaining only for a requested multi-shot continuation. Read recast-and-variants first for an Object Swap, a Motion Transfer recast, a Restyle, or batch variants.

Read only the mode-specific resources needed for the request. Reference paths
mentioned in prose are relative to this reference directory unless a link says otherwise.

- [Submission](submission.md) — Step 3 — Submit via MCP; Step 4 — Poll for completion.
- [Delivery And Manifest](delivery-and-manifest.md) — Step 5 — Download and save the asset; Step 6 — Write the shot.md manifest; Step 7 — Verify the prepared standalone prompt file; Step 8 — Report results.
- [Shot Chaining](shot-chaining.md) — Shot chaining workflow.
- [Recast And Variants](recast-and-variants.md) — route selection (VFX edit, Object Swap, Motion Transfer, Restyle), source audio preservation, shared subject map, batch variant rows, parallel execution, cost preview, and recast QA. Read before prompt writing for any swap, recast, or multi-variant request.
- [Character Scene Image](scene-image.md) - Default-on character-swap preparation,
  full combination preflight, image operation, selection and video rebinding.
- [Restyle And Motion Visual Reference](visual-reference.md) - Default-on actual
  frame plus optional supplied refs to Seedream; original video plus supplied
  refs and selected generated still to Seedance. Explicit off uses direct inputs;
  other swap classes and VFX do not acquire this preparation.

## Orchestration boundary

As the declared orchestrator, this mode sequences prompt writing, review,
registration, submission, persistence and QA under the workspace production
policy, and needs generation authorization for every paid step. Internal
prompt modes return packages to this execution mode. Missing inputs stop the run; a
technical success sets `review`, never approval.

## Prerequisites

- `BYTEPLUS_MODELARK_API_KEY` (compatibility alias `ARK_API_KEY`) set in environment or `.env`
- A supported generation transport under the workspace routing contract;
  prefer the connected Seed MCP surface, or its legacy Ark MCP equivalent.
  If MCP is unavailable before submission, use an authorized equivalent Ark CLI
  surface preserving the selected model, operation, inputs, native Draft,
  review, registry and persistence contracts. Reconcile ambiguous acceptance;
  never submit again through a fallback. If neither transport supports the
  contract, leave a prompt handoff rather than inventing a connection.
- Source video clip accessible as a local file path or URL
- Project directory exists under `projects/<project-name>/`

## Pipeline overview

```mermaid
flowchart TD
    IN["Authorized source transformation"] --> GATE
    GATE{"Inputs and applicable stage combinations supported?"} -->|No| HOLD["Report unresolved; no dependent generation"]
    GATE -->|Yes| SCENE
    SCENE{"Character swap, restyle or motion with visual preparation on?"} -->|No| PROMPT
    SCENE -->|Yes| REUSE
    REUSE{"Matching selected scene exists?"} -->|Yes| PROMPT
    REUSE -->|No| IMAGE["Register Seedream 5.5 scene request; generate and save"]
    IMAGE --> QA{"Actual still passes and is selected?"}
    QA -->|No| HOLD
    QA -->|Yes| PROMPT
    PROMPT[1. Compose prompt from selected internal mode] --> VALIDATE
    VALIDATE[2. Validate inputs and references] --> PREPARE
    PREPARE[Persist exact prompt and reviewed request] --> SUBMIT
    SUBMIT[3. Submit via resolved model and operation tool] --> POLL
    POLL[4. Poll via gen_task_get until terminal] --> CHECK
    CHECK{status?} -->|succeeded| SAVE
    CHECK -->|failed/cancelled/expired| ERROR[Report error + retry guidance]
    SAVE[5. Download asset to scene shot directory] --> MANIFEST
    MANIFEST[6. Write shot.md manifest] --> PROMPTFILE
    PROMPTFILE[7. Verify prepared prompt hash] --> REPORT
    REPORT[8. Report cost, latency, paths, last-frame]
```

Route selection precedes Step 1. A VFX edit takes its prompt from
[VFX edit](vfx-edit.md) and an Object Swap from [Object swap](object-swap.md); both
submit as an edit. Enabled character swaps first follow
[scene-image preparation](scene-image.md), retaining the original clip and
selecting the still before the video request is frozen and registered.
Restyle and motion transfer first follow [visual preparation](visual-reference.md):
image-stage source frame Image1, supplied refs Image2+; video-stage original
Video1, supplied refs Image1..N, selected still ImageN+1. With no supplied refs,
the generated still is downstream Image1. Original video controls motion/camera;
the still guides appearance, not a first frame. Character order stays unchanged.
Prompt-only returns both prompts and a pending scene slot without running that
branch; analysis-only does not prepare an image. Unknown combinations or an
unselected still block dependent generation, never silently disable the stage.
A Motion Transfer recast takes its prompt from
[Motion recast](motion-recast.md) and submits on the motion reference route
or its full-frame edit fallback. A Restyle takes its prompt from
[Restyle](restyle.md) and submits on its edit route (reference route as the alternative). Object Swap, Motion
Transfer and Restyle preserve source or native audio under verified capabilities;
no muted-input, extraction or post-mux step is required,
and Object Swap and Motion Transfer first run [Source analysis](source-analysis.md) once per
source. Batch variants repeat Steps 1–8
per variant row, with the applicable full-duration preview, a side-by-side
against the source, and a Studio frame per row. This orchestrator owns that
sequencing; see [Recast And Variants](recast-and-variants.md).

A separate partial probe is optional for a bounded uncertainty and requires
explicit span and generation-scope approval. Preserve source fractional
duration, frame count, FPS, timestamps, cuts, speed, final spoken word and audio
tails. A probe cannot authorize a full-duration final. Prompt-only requests
return creative text and unresolved settings without uploads, initialization,
request files, registration or submission.

## Before/after demo recipe (turnkey)

This example uses the retained regular 2.5 route. For other models, verify
the source generation and the edit separately using their [execution
profiles](../../../contracts/seedance-execution-profiles.md). An ordinary
preview cannot be promoted. Bind the actual selected BEFORE output to the
AFTER edit. Never add a paid comparison pass without authorization.

1. BEFORE — Seedance 2.5 T2V draft, `resolution: "480p"`, boolean `draft: true`, `16:9`, natural duration (4–30s), optional selected character references, written with a shot plan (one action and its intent per shot, a
   lens intent, a stated camera move and a named light source). Save + manifest.
2. `media_upload` the BEFORE clip; record its `object_key` in the project
   `ref_cache.json` with content SHA-256 and storage scope. Re-presign unchanged
   objects on demand; re-upload only for changed content or a missing object.
3. AFTER — `seedance_create_task`, verify the live edit-mode token,
   `resolution: "480p"` and boolean `draft: true`,
   `@Video 1` = the BEFORE URL; `duration` and `ratio` auto-lock. Write the
   prompt with [VFX edit](vfx-edit.md) (2.5 editing section). Review and select the
   draft comparison before final generation. Promote the selected BEFORE,
   inspect and select it, then bind that final source to a separately reviewed
   and registered native AFTER draft before promotion. Recheck the AFTER output
   against its current source; a changed BEFORE invalidates the draft source binding.
4. Transcode the AFTER (usually HEVC) to H.264 for review/web — see the
   "Delivery transcode" recipe in Step 5. Keep the HEVC master.
5. Comparison — if the halves differ mainly in audio (language swap / dialogue
   rewrite), use the staggered one-at-a-time split from
   `ffmpeg-side-by-side-comparison`; otherwise a simultaneous `hstack`.
   The comparison and the H.264 transcode are review material; a deliverable
   composite is placed in Studio and rendered with `studio_project.py render`.
6. Studio and manifests — complete Steps 6–7, add the source, prompt, outputs,
   comparison and QA to the manifests, run `studio_project.py sync`, open the
   project in Studio, and pass the stage-exit checks (pre-Studio canvas projects: the
   canvas `shot-generation` freshness check). Then set `review`; a passing temporal
   review and mode-authorized, hash-bound decision may set `approved`.

## Inputs

| Input | Required | Description |
|---|---|---|
| `source_video` | Yes | Local path or URL to the source clip to edit |
| `change_description` | Yes | Plain-language description of the VFX change |
| `project` | Yes | Project name (kebab-case, must exist under `projects/`) |
| `scene` | Yes | Scene ID (e.g. `scene-01`) |
| `shot` | Yes | Shot ID (e.g. `s01_sh010`) |
| `element_refs` | No | List of element reference paths (characters, locations, props) |
| `resolution` | No | Exact standard 2.5 and covered Premium require `"480p"` and boolean `draft: true` first in both review modes. Resolve conflicts without dropping the flag. Other routes use verified stage settings. Ordinary previews and direct finals omit both Draft fields. |
| `duration` | No | For 2.5 edit, validate source length and omit auto-locked duration; legacy limits require live operation evidence |
| `ratio` | No | Inherit the source in edit modes where ratio auto-locks; use supported explicit values only |
| `return_last_frame` | No | Default `true` (enables shot chaining) |
| `safety_identifier` | No | Default `<project>-<scene>-<shot>` |

## Step 1 — Write the VFX prompt

Compose the prompt with [VFX edit](vfx-edit.md) after resolving the model and
operation. The default 2.5 edit uses its structured edit-goal grammar. The
legacy 2.0 branch uses the following natural-language heading structure:

```text
Asset preparation:
@Video 1: source clip — [subject, action, camera motion, duration]
@Image 1: [element reference] — [role]

Subject definitions:
Define the [features] in @Video 1 as [Label]

Prompt:
Task type: Video Editing
Strictly edit @Video 1, and modify [what changes] at [timestamp]. Preserve [locks].

[New world — full description of the replacement or added environment/element]

Lighting: [embedded lighting]
Space: [foreground, midground, background depth]
Timing: [if applicable]
Audio: [diegetic only]

Quality and constraints:
Quality: photoreal, [look/grade], [observable detail criteria]
Constraints: [NON-IP, face protection, no-warp, camera-motion lock]
```

Use the user's `change_description` with the selected internal mode guide to
compose the prompt text. Do not invoke Seed Genjutsu again.

## Step 2 — Validate inputs

Before submitting, verify:

1. **Source video exists** — confirm the local file path resolves or the URL
   is reachable. If local, note the file size (large base64 uploads compete for
   bandwidth; the MCP server handles encoding).
2. **Element references exist** — for each path in `element_refs`, confirm the
   selected file exists with current hashes and declared roles. Individual
   character views, location/prop images and enabled selected scene stills
   retain their own source and selection lineage. Never bind a
   storyboard, board panel or sketch grid: its panel numbers and drawn look
   leak into the video and output-copyright rejections rise.
3. **Source role** — use the selected clip in the supported video role.
4. **Prompt is complete** — use the selected model/operation checklist.
   Apply 2.5 edit-goal grammar to 2.5 edits and legacy heading rules only to
   the legacy path. Include observable face-fidelity criteria when relevant.
5. **Model and operation** — resolve the model, transport tool, edit operation,
   and reference mode before choosing a checklist. Default 2.5 edit uses
   `seedance_create_task` with `omni_reference_task_type: edit`; 4K follows the
   4K routing in `.agents/contracts/routing.md` and needs live tool evidence for
   the chosen path. Faces
   require fidelity QA, not a model switch.
6. **Duration and mode compatibility** — for 2.5 edit, validate source length
   against live edit limits and omit auto-locked `duration` and `ratio` fields.
   On a 2.0 path, validate its operation-specific limits. A generation maximum
   is not evidence of edit support. Mixed first/last-frame and reference bundles
   require explicit capability evidence even when chaining is requested.
7. **Project/scene/shot directory exists** — create it if missing:
   - `projects/<project>/scenes/scene-NN/sNN_shNNN/`

## Error handling

| Error | Cause | Action |
|---|---|---|
| `InputVideoSensitiveContentDetected.PrivacyInformation` | Provider rejected the video input | Record the exact error and stop the affected route. |
| Content safety rejection | Provider rejected the request or output | Preserve code/reason and request/task evidence; review the flagged content, then make a legitimate reviewed revision or seek provider support |
| `OutputVideoSensitiveContentDetected.PolicyViolation` | Provider-reported policy rejection; cause may be unknown | Record the exact evidence without presuming a false positive; use support/appeal or a legitimate content correction, not wording intended to evade the filter |
| `resource download failed` (`InvalidParameter` on the video reference) | Presigned reference URL expired or a transient fetch failure | Call `media_presign` with the recorded `object_key` for a fresh URL and resubmit |
| Invalid reference format | Video URL unreachable, image not valid PNG/JPEG | Verify file paths; re-encode images as PNG; use `kind: "base64"` for local files |
| Prompt too long | Exceeds 32,000 character limit (the MCP `seedance_create_task` video-generation tool accepts up to 32,000 characters) | Condense `New world:` and `Lighting:` sections; remove redundant detail |
| Local timeout / unknown acceptance | Completion or acceptance is unresolved | Retain `submission_unknown`; reconcile the same request, poll its known task ID, and never automatically resubmit |
| Provider terminal expired | Provider confirms expiration | Record terminal evidence; any authorized new take gets a new prepared operation and reviewed request |
| Face warp in output | Observed fidelity defect; cause unresolved | Review source detail, motion, references, and locks; record one requested delta and select a supported resolution for any authorized new take |
| Camera motion drift | Camera lock too vague in `Locks:` | Specify exact motion type (handheld bob, lateral sway, tracking speed) and add "frame-for-frame" lock; resubmit |

Always surface the `task_id` in error reports — it is the reference for support
and debugging.

## Cost considerations

VFX shots using Seedance 2.0 at 4K with audio are the **most expensive**
generation mode in the workspace. Each 4K VFX take costs significantly more than
a 1080p text-to-video take.

For 4K delivery verify ordinary generation and native Draft promotion separately under the workspace routing contract. Preserve explicit model pins and the required preview workflow.

Guidelines:
- **Default to a single take** (`t01`) for VFX development. Generate multiple
  takes only for final selection.
- **Use a supported variation tool for the resolved model/operation** when the user
  requests multiple takes and current capability evidence supports that model,
  operation, and resolution. Prepare and track each variation independently;
  choose concurrency within the transport limits.
- **Report costs when known.** A requested supported resolution does not require
  a separate financial approval or an estimate before submission.
- **Cache and reuse** — if a take is approved, mark `status: approved` in the
  manifest. Do not regenerate approved takes.

## Pipeline checklist

Before declaring a VFX shot complete, verify:

- [ ] **Prompt reviewed** — 2.5 edit-goal grammar and checklist for 2.5 edits;
      legacy natural-language headings/checklist only for the supported 2.0 branch.
      The complete review is bound to the exact prepared request hash.
- [ ] **Supported model/mode/resolution** — face/detail fidelity included in QA
- [ ] **Visual preparation** — applicable mode's complete image/video combinations,
      measured frame lineage, ordered supplied refs and actual selected still
      are current; changed creative bindings need a new video Draft.
- [ ] **Final audio re-checked** — a promoted final's audio is not byte-identical
      to the draft's
- [ ] **Chaining inputs** — requested last-frame output and the next shot
      reference roles are supported by the selected model/operation.
- [ ] **Audio mode** — matches the request and uses only supported parameters.
- [ ] **Task submitted** — the resolved tool acknowledged a task ID: normally
      `seedance_create_task` for 2.5 edit; the verified legacy tool for 2.0.
- [ ] **Task polled** — `gen_task_get` returned `status: succeeded`
- [ ] **Video saved locally** — asset in `scenes/scene-NN/sNN_shNNN/`
- [ ] **Last frame saved** — PNG alongside the video (if chaining)
- [ ] **`shot.md` manifest written** — full YAML frontmatter with model, prompt
      references, seed, params, cost, status, artifacts
- [ ] **Prepared prompt verified** — the immutable `prompt_...md` snapshot was
      saved before submission beside the planned output and its hash still
      matches the request and `shot.md`.
- [ ] **Cost recorded** — estimated cost, confirmed billing, and provider usage
      remain separate; unavailable fields are recorded as unavailable.
- [ ] **Status set** — technical success enters `review`; a mode-authorized,
      hash-bound decision records `approved` or `rejected` after actual QA.
- [ ] **No secrets in manifest** — API keys, tokens, credentials never in
      frontmatter or prompt files

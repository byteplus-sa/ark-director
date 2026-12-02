# Recast And Variants

Focused reference for [Execution](execution.md). Read [the entrypoint](execution.md) for mode selection,
[Submission](submission.md) before a provider call and [Delivery And Manifest](delivery-and-manifest.md)
after acceptance. This adds route selection, the shared subject map and batch variant orchestration.

- [Route selection](#route-selection)
- [Subject map step](#subject-map-step)
- [Batch variant mode](#batch-variant-mode)
- [Parallel execution](#parallel-execution)
- [Cost preview](#cost-preview)
- [Reference inputs](#reference-inputs)
- [Recast and variant QA](#recast-and-variant-qa)

## Source timing

Preserve the full measured source: fractional duration, frame count, fps, decoded timestamps, cuts,
playback speed, the final word and audio tails. Keep the original picture and sound unless a
specific derivative is approved.

Missing or malformed timing measurements stop an execution-ready package. Never guess duration,
round a supplied value, or invent inspection evidence; request valid measurements in an unresolved handoff.

A timing adaptation requires a specific current provider requirement for the selected model, operation and
transport, plus explicit derivative adaptation approval from the user after explaining alternatives and
timing/audio effects. `approve_for_me` does not supply that approval. Empirical stability advice,
prior-run tolerances and creative selection do not establish a requirement.

Denied or missing adaptation approval leaves the original unchanged: no derivative is prepared and
no incompatible request is recommended for submission. Offer unselected source-preserving alternatives.

For an approved derivative, record source SHA-256, derivative SHA-256, the exact window, command,
timing delta and audio consequences. Keep source and derivative measurements separate; preserve
independent picture and sound spans. Never overwrite the original or extend the approved scope.

No automatic 8n+1 frame recipe or whole-second rounding is permitted. Do not trim, pad or retime
to satisfy a preferred length. Check current input limits; a suggested split is not an approved split.

These timing rules govern referenced recipes: examples, repair suggestions and old ladders do not authorize
adaptations or extra probes. If a reference conflicts, preserve the full timeline and approval gates above.

An output mismatch remains unresolved after measuring picture, saved audio, timestamps, cut boundaries
and playback speed and inspecting opening/ending sync. Never hide it with `-shortest`, padding or truncation.
Retain the masters, report lost frames, the final word or sound tails, and obtain the same requirement
evidence and specific approval before a corrective adaptation.

An optional partial probe is a needs-based proposal for a bounded uncertainty, requiring explicit approval
of its window and additional generation scope. It is not delivery and never changes the full source target.
Record its span and hashes separately; a passing probe cannot replace the full-duration native Draft
or approve untested opening/ending content.

Every new Seedance 2.5 generation uses explicit `resolution: "480p"` and boolean `draft: true` in every review
mode, including an approved probe. Missing native Draft controls stop the package until capability or
transport conflicts are resolved; never drop `draft` or substitute plain 480p. Review and select the
full-duration native Draft before supported promotion by `draft_task_id`.

## Route selection

Choose one route per variant row before writing a prompt. An edit preserves source pixels outside
the changed region; a recast rebuilds everything except motion.

| Route | Use when | Prompt source | Operation |
| --- | --- | --- | --- |
| VFX edit | Add, remove or restyle an effect, environment or element while the source cast and camera stay | [VFX edit](vfx-edit.md) (2.5 edit grammar) | `omni_reference_task_type: edit` |
| Object Swap | Replace one named character, outfit, product, prop, object or the location and preserve everything else | [Object swap](object-swap.md) | `omni_reference_task_type: edit` |
| Motion Transfer | Keep the source motion, camera path, timing and cuts; rebuild cast, wardrobe, product, location and style from locked references | [Motion recast](motion-recast.md) | R2V (below; inspect route evidence in the native Draft); fallback full-frame edit |
| Restyle | Redraw the whole clip in a new visual medium; keep the performance, motion, camera, cuts and same place; words-only style guidance is valid | [Restyle](restyle.md) | Supported full-frame edit; reference route as the alternative; selected environment imagery is optional |

Decision rules:

- One replaced element with everything else preserved is Object Swap, even when
  the element is a person. Two or more replaced subjects, or any location
  replacement combined with a cast change, is Motion Transfer.
- A preset look (period, claymation, noir, market localization) over the whole
  frame with a new cast is Motion Transfer. A new medium over the original cast
  and place is Restyle. A grade or effect over the original look is a VFX edit.
- Honor explicit words-only Restyle across the full frame on the off branch.
  Restyle/motion default to [visual preparation](visual-reference.md) without supplied images; the brief defines look, not permission.
  Keep supplied roles/hashes, original authority and unresolved targets.
- When a row changes only the product, prefer Object Swap over Motion Transfer;
  it keeps more of the approved source and needs fewer references.
- A single-character swap defaults to [scene-image preparation](scene-image.md).
  Precheck both complete combinations and reuse selected scenes; explicit off and other swap classes skip the character stage.
  Restyle/motion use frame-first prep, supplied Image1..N then selected ImageN+1 downstream (Image1 if none).

### Submission parameter differences

Every route submits through `seedance_create_task` on Seedance 2.5.
Object Swap, Motion Transfer and Restyle bind the source as `@Video 1` (`videos[].role = "reference_video"`),
selected element sheets and portrait references as
`images[].role = "reference_image"`, with audio handling verified for the exact
model, operation and transport, per the
[video-to-video inputs contract](../../../contracts/video-to-video-inputs.md).
Native generated audio is sufficient unchanged. No mute/extract/mux pass is
required. Explicit silence, exact supplied masters and audio edits stay scoped;
unknown support is unresolved. Record actual settings, not copied examples
from [Submission](submission.md) or [Delivery And Manifest](delivery-and-manifest.md).

| Field | VFX edit / Object Swap | Motion Transfer (R2V) | Motion Transfer fallback | Restyle Route A (edit) | Restyle Route B (reference) |
| --- | --- | --- | --- | --- | --- |
| `omni_reference_task_type` | `edit` | `auto`, or a type confirmed by current capability evidence | `edit` | `edit` | `auto`, or a type confirmed by current capability evidence |
| `@Video 1` meaning | Editing master; pixels outside the change persist | Motion authority only: motion, poses, screen positions, camera, cuts, timing | Editing master with full-frame replace-all-subjects-and-environment scope | Editing master; every surface redrawn in the style | Authority for composition, poses, camera, cuts and timing |
| `ratio` | Omit; locks to the source | Set explicitly to the source ratio | Omit; locks to the source | Omit; locks to the source | Set explicitly to the source ratio |
| `duration` | Omit; source timeline is authoritative, verify actual output timing | Full measured fractional source length only if supported; otherwise unresolved, never round | Omit; source timeline is authoritative | Omit; source timeline is authoritative | Full measured fractional source length only if supported; otherwise unresolved, never round |
| `images` | Selected target views; enabled character swaps reserve Image1 identity and Image2 scene, extras from Image3. Verify total simultaneous roles/counts | 1–8 subject references plus location; warn above | 1–5 references; split the shot above that | Optional selected style images, same-place environment and anchors within the verified budget | Optional selected style images, same-place environment and anchors within the verified budget |
| `resolution` | `480p` for every new probe and full-duration Draft; promote to a supported final resolution | Same | Same | Same | Same |
| `draft` | Boolean `true` for every new generation | Same | Same | Same | Same |

These native Draft parameters apply in every review mode. Resolve a conflicting
schema or transport before submitting; never omit `draft` or use plain 480p.

The Motion Transfer default route rebuilds appearance from a selected character reference and a text-described location (see [Motion recast](motion-recast.md)). For other
cases (multiple subjects, a location image, a moving camera), inspect the
full-duration native Draft for whether R2V with `@Video 1` as a motion reference
rebuilds appearance rather than retaining source pixels. An extra partial
route probe is optional and follows [Source timing](#source-timing):

1. Use the first row's full-duration native Draft as route evidence when
   applicable. Only propose a separate bounded probe for an unresolved question
   that warrants it, and wait for explicit probe scope approval.
2. Inspect the actual take for appearance rebuild: new faces, wardrobe and location
   present in every frame, and no retained source pixels.
3. Record the outcome once as a hash-bound project decision (route, operation
   type, task ID, measured span and evidence). Reuse applicable evidence across
   rows without treating partial evidence as full-duration QA.
4. If the take retains source appearance, propose the full-frame edit fallback
   for affected rows under the caller's authorization. The prompt changes route, so it returns to
   [Motion recast](motion-recast.md) for the fallback wording and mode-appropriate
   request review before any further submission.

## Subject map step

For production, run [Source analysis](source-analysis.md) once per approved source
clip before any execution-ready row prompt. It writes `subject_map.json` (and a readable table) beside the source
clip, bound to the original source SHA-256; any approved adaptations are
recorded as derivatives of that hash. All variant rows share that one map.
Prompt-only work can return provisional text with unresolved mappings and
settings, without uploads, map writes, locks or generation.

- Every row's prompt cites subject, object and cut IDs from the shared map, so
  mappings stay comparable across variants.
- Any `ambiguities` entry with `resolution: null` blocks execution-ready
  prompts for every row that uses the source. Resolve each ambiguity against
  extracted frames, re-run or amend the map, and record the change before
  confirming the affected mapping.
- A changed source hash (a new trim, a different approved take) invalidates the
  map and every prompt and review derived from it.
- An explicitly approved optional key-beat probe uses a separate derivative.
  Record its exact window, source and derivative SHA-256, audio consequences
  and `ref_cache.json` entry; cite only cuts and subjects inside that window.
  Never promote that partial take as full delivery or change the full source.
- VFX edits that touch no subject may skip the map when the user does not
  request batch variants; Object Swap and Motion Transfer always use it.

## Batch variant mode

Batch mode turns one approved source take into N variants. The source must be
`approved` under the project's `approval_mode` before any row starts.

### Variant table

Record the table in `scenes/scene-NN/variants.md` beside the source scene. The
main agent owns this file; rows change under the project's `approval_mode`,
preserving explicit user locks. `review_mode` controls review depth
independently and does not decide who approves.

| Column | Content |
| --- | --- |
| `variant_id` | Lowercase kebab-case, stable, for example `market-a-soda` |
| `market` | Market or locale; drives location, signage language and cast brief |
| `talent` | Element ID of the replacement cast member(s), or `keep` |
| `product` | Element ID of the replacement product, or `keep` |
| `location` | Element ID of the replacement location, or `keep` |
| `preset` | Named look from [Motion recast](motion-recast.md) or style from [Restyle](restyle.md), or `none` |
| `audio` | Audio intent: native/source preservation, exact master, silence or an explicitly requested edit |
| `resolution` | Final resolution for this row; lowest suitable |
| `route` | Derived from [Route selection](#route-selection) |
| `shot` | Assigned shot ID for the row's folder |

A row whose only change is `product` routes to Object Swap; any row that
changes `talent` for more than one subject, or `talent` plus `location`, routes
to Motion Transfer.

### Folder and ID naming

Follow the workspace asset-naming contract
([asset naming](../../../contracts/asset-naming.md)):

- Each variant row is its own shot folder in the source scene, numbered after
  the source in gaps of ten: source `s01_sh010`, rows `s01_sh020`,
  `s01_sh030`, and so on. Very large batches may use one scene per market.
- Number takes in actual execution order: normally the full-duration native
  Draft is `t01` and its promotion is `t02`. An explicitly approved optional
  probe or legitimate revision gets its own next take and prompt snapshot;
  there is no reserved mandatory probe. Record `take_role: probe | full | final`
  in `shot.md`.
- Each take has an immutable `prompt_<scene>_sh<NNN>_t<NN>_v<NN>.md` beside it.
- The comparison render sits in the row folder, for example
  `s01_sh020_compare_v01.mp4`.
- The row's `shot.md` records `variant_id`, `route`, source shot, source
  SHA-256, `subject_map.json` SHA-256 and the element hashes it used.

### Per-row sequence

Each row runs the same gated sequence. A row may start once its inputs are
stable; it does not wait for unrelated rows.

1. **Elements.** Lock the row's talent, product and location references per
   the element-identification contract: selected character references, and an authorized download for real
   brands and products. Separate images per
   view; no collages. Reuse an element another row already approved instead of
   regenerating it.
   Enabled character rows prepare and select their scene still under
   [scene-image preparation](scene-image.md) before video prompt freeze.
   Enabled restyle/motion rows use [visual preparation](visual-reference.md) with both-stage preflight, registration, actual QA and selected reuse.
   Append the still after all supplied refs; missing uploads disable neither prep nor canon.
   Each image operation needs scoped authorization, review, registration,
   actual QA and a selection; do not fan out duplicate shared image requests.
2. **Prompt.** Write it with the route's internal mode guide: [VFX edit](vfx-edit.md) for VFX
   edit, [Object swap](object-swap.md) for Object Swap, [Motion recast](motion-recast.md) for
   Motion Transfer and [Restyle](restyle.md) for Restyle. Every
   source subject gets a mapping or an explicit disposition from the shared
   subject map. No overlay text in the prompt.
3. **Prompt review.** Use compact inline preflight in default `review_mode`;
   use `prompt-review` in strict mode or on explicit review request. Review the
   exact prepared request for the full-duration Draft, any approved extra probe
   and the final. Each request hash needs current evidence, including any
   explicit required rules, in either mode. Resolve CRITICAL and MAJOR findings;
   never ignore a failing, incomplete or stale supplied report.
4. **Optional extra probe.** Only when a bounded uncertainty warrants it and
   the exact span and additional generation scope are explicitly approved,
   submit that separate partial native Draft with `resolution: "480p"` and
   boolean `draft: true`. Inspect and record its limited evidence; it cannot
   approve the full span. If it fails, resolve the failure before promotion.
5. **Full duration, then final.** Start with the full-duration native Draft by
   default, using `resolution: "480p"` and boolean `draft: true`, preserving
   all measured fractional timing. No additional probe is a prerequisite.
   Promote that selected take using `draft_task_id` after QA and the
   project-mode selection pass. Each rung is a separately reviewed request.
6. **Side-by-side.** Render the final against the source with
   `ffmpeg-side-by-side-comparison`: a simultaneous `hstack` for visual
   changes, the staggered split when the rows differ mainly in audio.
7. **Studio entry.** Record the source, prompt, Draft, any approved probe, final, comparison, QA and
   task provenance in the row's shot manifest, run `studio_project.py sync`, and
   pass the stage-exit checks in the
   [production policy](../../../contracts/production-policy.md) (pre-Studio canvas projects
   with `showcase.json`: regenerate the canvas and pass
   `--check --stage shot-generation`). Set `review`; approval follows the
   project's `approval_mode` after QA passes.

## Parallel execution

Apply the parallel production rules in AGENTS.md.

- **One agent per variant row.** It owns exactly that row's shot folder, its
  elements when no other row shares them, its prompts and its provider
  operations. Assign a shared element to one owner; other rows wait for its
  approval.
- **Critical path first.** The subject map and applicable route evidence
  inform the fan-out; the first full-duration native Draft can supply that
  evidence. Extra probes require explicit scope approval. Element work for
  all rows may start in parallel with source analysis.
- **Serialize shared state.** The main agent, or a single designated writer,
  applies every change to `task_ids.json`, the Studio project (or pre-Studio
  canvas `showcase.json`), `ref_cache.json`, `variants.md` and selection manifests. Row agents hand prepared operations,
  acknowledged task IDs and review entries to that writer; they never write
  those files concurrently.
- **Never submit the same request twice.** Each prepared operation has one
  owner and one transport. A row agent never resubmits another row's request,
  and no request goes through a second agent or transport.
- **Reconcile ambiguous timeouts.** A no-ID timeout becomes
  `submission_unknown`; reconcile with the provider task list before any retry.
  A poll timeout resumes the recorded task ID.
- **Upstream changes revalidate.** A changed source take, subject map or shared
  element invalidates dependent prompts, reviews and probes in every row.
  Speculative row work never changes an approved input or user selection.
- **Concurrency limits.** Respect transport and account concurrency; queue rows
  rather than exceed them. The main agent integrates rows, runs final Studio
  verification and reports to the user.

## Cost preview

Report a cost preview when pricing is available; missing estimates do not block the requested batch
and no financial confirmation is required. Preserve requested row count, duration and resolution.
A creative scope change still follows the project's approval mode.

| Row | Route | Optional approved probe (s × res) | Full native Draft (s × res) | Promotion (s × res) | Estimated total |
| --- | --- | --- | --- | --- | --- |
| `market-a-soda` (fictional example) | Object Swap | none by default | measured source seconds × 480p | measured source seconds × 1080p | from rates |
| ... | | | | | |
| **Total** | | Σ probe seconds | Σ full Draft seconds | Σ promotion seconds | Σ |

- Estimate each line as seconds × per-second rate at that resolution, from
  current pricing evidence (`arkcli-pricing`) or the usage of a comparable
  confirmed task. State the source of the rate.
- Batch total sums each row's full Draft and promotion, plus only explicitly
  approved optional probes or revisions and enabled scene-image generation.
  Count a reused identical selected scene only once. Use measured fractional spans;
  do not invent or round durations for a cost estimate.
- Use native 480p for probes and full tests, then a supported promotion
  resolution. A different delivery size uses an authorized post resize or an
  explicit user decision; it does not authorize a fresh non-Draft generation.
- Keep the estimated cost separate from confirmed billing. Record the confirmed
  cost per task in `task_ids.json` and the row's `shot.md` when available, and
  report actual totals against the preview.

## Reference inputs

Use the selected source video and replacement image in the supported roles. Describe people by observable features in the subject map and honor any limits the user supplied. See the [video-to-video input contract](../../../contracts/video-to-video-inputs.md).

- **Privacy rejections.** A `PrivacyInformation` or other sensitive-content
  rejection is evidence to diagnose. Record the code, task and inputs, stop the
  affected row and report. Follow the contract's rejection rule; do not blur,
  crop, swap or re-encode inputs, or reword the prompt, to get past it. When the
  rejection concerns the shared source, pause every row that uses it.

## Recast and variant QA

Inspect the actual full-duration Draft and final by playback, not only a
contact sheet; inspect any approved probe separately within its recorded span.
Record each check as pass, fail or not applicable in the row's `shot.md` and
Studio frame (pre-Studio canvas: canvas entry).

- [ ] **Residual originals.** The replaced product, wardrobe, prop, person or
      location does not appear in any frame, including reflections, edges,
      entries and exits.
- [ ] **Subject count.** Each cut shows the subject map's people and
      swappable objects minus those with a `remove` disposition, with no
      extra or missing subjects.
- [ ] **Accessory bleed.** New characters wear only what their references
      show; no glasses, jewelry, hats or logos carried over from the source.
- [ ] **Identity per appearance.** Each mapped identity holds on every
      appearance, after occlusions, turns and cuts, including profile views.
- [ ] **Contact points.** Hands, grips and object contacts land where the
      subject map records them; no floating or merged objects.
- [ ] **Motion fidelity.** Poses, screen positions, camera path, decoded
      timestamps, playback speed, cuts and full fractional duration match
      the approved source. A prior-run tolerance does not establish a pass.
- [ ] **Audio preservation.** Actual sound matches the row's `audio` column, the
      final word and audio tails remain intact, and speaking subjects stay in
      sync at opening, middle and ending. A mismatch is unresolved, never
      hidden with automatic padding, truncation or `-shortest`.
- [ ] **No baked text.** No captions, taglines, CTAs or new signage copy in the
      footage; add on-screen text in post.
- [ ] **Logo and label fidelity.** Real product labels match the approved
      element; inspect the product on every appearance.
- [ ] **Technical.** Decode, streams, resolution, duration and audio probed;
      the HEVC master is kept and a review-safe H.264 derivative produced.

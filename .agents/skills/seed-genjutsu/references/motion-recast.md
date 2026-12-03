# Motion recast

Mode reference for [Seed Genjutsu](../SKILL.md). The entrypoint's selected
scope and current workspace contracts take precedence over these recipes.
Internal mode links load guidance; they do not invoke another skill.

**Prompt-only:** return a provisional prompt with proposed references and
unresolved source facts or execution settings. Do not invent inspection or
approval. This scope needs no uploads, production locks, dependent asset
generation or production-state writes; QA and submission steps apply only
to separately authorized production. Open mappings cannot become confirmed
dispositions or an execution-ready package.

Motion Transfer rebuilds everything a viewer sees and keeps only how it moves.
The source clip supplies body motion, pose sequence, screen positions, camera
path, framing changes, hard cuts and timing. Locked reference images supply the
new cast, wardrobe, products, location and style. An approved text-defined
incidental target may supply appearance where no user image exists; canon
requirements and ambiguous targets remain unresolved, never guessed.

Load [visual reference preparation](visual-reference.md): default-on actual
source frame plus optional supplied target/style/scene refs goes to Seedream 5.5.
The video binds original source, supplied refs in order and selected generated
still last (Image1 if none). Explicit off, words-only or no-image-generation
uses the direct recipe; missing user images are not opt-out. Prompt-only returns
two prompts with pending evidence. Target anatomy/wardrobe and explicit
per-subject mappings win appearance; the video still controls moving performance.

## Boundary

| Need | Skill | Source pixels |
| --- | --- | --- |
| Rebuild cast, world and look around the same performance | this mode | Discarded; only motion and timing survive |
| Replace one character, outfit, product, prop or location | [Object swap](object-swap.md) | Preserved outside the swapped element |
| Redraw the same cast and place in a new medium | [Restyle](restyle.md) | Content kept; rendering replaced |
| Add effects, weather or relight | [VFX edit](vfx-edit.md) | Preserved outside the edit scope |

If the user wants to keep the original people, faces or location and change
only one thing, route to Object Swap. If they want the same people in a new
medium, route to Restyle. If they want new people in a new place doing exactly
what the source people did, stay here.

## Input and output contract

Input:

- A source clip inspected per the
  [video-to-video inputs contract](../../../contracts/video-to-video-inputs.md)
  (duration, fps, aspect ratio, audio presence, cuts, SHA-256), retaining its source audio.
- Either a `subject_map.json` from a separate subject-mapping step, or the
  agent's own inspection of the source (see
  [multi-subject mapping](multi-subject-mapping.md)). Use a subject
  map only when its `status` is `ready`; open ambiguities block confirmed
  mappings and an execution-ready prompt.
- Optional approved target elements with hashes, one image per view. Use selected
  character views or authorized downloads when available. Sufficiently defined,
  approved text targets can guide frame-only still preparation; required canonical
  assets remain mandatory under element identification.
- The requested style (a named preset or free text) and audio requirements.

Output: a recast prompt package containing the ordered `@Video`/`@Image`
bindings with roles and hashes, the disposition table for every source subject,
the prompt text, the selected route and parameters, the reference-count check,
the audio route and the test-ladder rung it targets.

## Source timing

Preserve the full measured source: fractional duration, frame count, fps,
decoded timestamps, cuts, playback speed, the final word and audio tails.
Keep the original picture and sound unless a specific derivative is approved.

Missing or malformed timing measurements stop an execution-ready package.
Never guess duration, round a supplied value, or invent inspection evidence;
return an unresolved handoff requesting valid measurements.

A timing adaptation requires a specific current provider requirement for the
selected model, operation and transport, plus explicit derivative adaptation
approval from the user after explaining alternatives and timing/audio effects.
`approve_for_me` does not supply that approval. Empirical stability advice,
prior-run tolerances and creative selection do not establish a requirement.

Denied or missing adaptation approval leaves the original unchanged: no
derivative is prepared and no incompatible request is recommended for
submission. Offer unselected source-preserving alternatives or a handoff.

For an approved derivative, record source SHA-256, derivative SHA-256, the
exact window, command, timing delta and audio consequences. Keep source and
derivative measurements separate; retain independent picture and sound spans.
Never overwrite the original or extend the approved scope.

No automatic 8n+1 frame recipe or whole-second rounding is permitted. Do not
trim, pad or retime to satisfy a preferred length. Check current input limits;
a suggested split is not an approved split.

These timing rules govern referenced recipes: examples, repair suggestions
and old ladders do not authorize adaptations or extra probes. If a reference
conflicts, preserve the full measured timeline and the approval gates above.

An output mismatch remains unresolved after measuring picture, saved audio,
timestamps, cut boundaries and playback speed and inspecting opening/ending
sync. Never hide it with `-shortest`, padding or truncation. Retain the masters,
report lost frames, the final word or sound tails, and obtain the same
requirement evidence and specific approval before a corrective adaptation.

An optional partial probe is a needs-based proposal for a bounded uncertainty,
requiring explicit approval of its window and additional generation scope.
It is not delivery and never changes the full source target. Record its span
and hashes separately; a passing probe cannot replace the full-duration native
Draft or approve untested opening/ending content.

Every new Seedance 2.5 generation uses explicit `resolution: "480p"` and boolean
`draft: true` in every review mode, including an approved probe. Missing native
Draft controls stop the package until capability or transport conflicts are
resolved; never drop `draft` or substitute plain 480p. Review and select the
full-duration native Draft before supported promotion by `draft_task_id`.

## Hard rules

1. **Every visible source subject gets a disposition**: mapped to a reference,
   removed, or kept as a background extra. Never write "replace everyone" or
   any wording that leaves the model to guess who becomes whom.
2. **Supplied references come only from approved elements** or authorized
   downloads with current SHA-256. Use separate images per view, never collages.
   Selected scene preparation may visualize approved text-defined incidental
   targets when no supplied images exist; it does not bypass canon locks.
3. **Bind character views in request order.** Use the provider's supported image
   reference role for each selected subject. Brands and products follow
   [element identification](../../../contracts/element-identification.md).
4. **Rejections are diagnosed, not routed around**, per the contract's
   [rejection rule](../../../contracts/video-to-video-inputs.md#provider-rejections).
5. **Stay within recommended reference ranges**: 1–8 distinct subjects in R2V,
   1–5 reference images in edit mode, source under 20 s for edit. Above those,
   warn the user that stability drops and propose splitting into shots.
6. **No baked text.** Keep generated footage free of captions, taglines, CTAs,
   end cards and legible signage copy; add text in post.
7. **Preserve audio unchanged.** Native audio is sufficient when supported;
   no mute/extract/mux pass is required. Select capability-verified handling in
   [audio and lip-sync](audio-and-lipsync.md).
8. **Native Draft first**: use the full measured source span with
   `resolution: "480p"` and boolean `draft: true` in every review mode.
   An extra key-beat probe is optional, needs-based and explicitly approved;
   it does not replace full-duration QA or authorize shortening delivery.
   Promote the selected draft with only `draft_task_id`, `resolution` and
   `watermark`. Resolve capability or transport conflicts before submission;
   never drop `draft` or substitute plain 480p.

## Mode selection

The default route binds target views as images and the source as a motion reference. Evaluate multi-subject, location-image and moving-camera
cases in the full-duration native Draft and record the result. Do not infer
route verification from another run or require an extra partial probe.

- **Default route: multimodal R2V.** Bind the source as
  `@Video 1` with role `reference_video`, stated as a motion-only reference.
  Bind targets as `reference_image`. Set `omni_reference_task_type` to `auto`,
  `ratio` to the source ratio and `generate_audio` from the supported audio route. Set `duration`
  to the full measured fractional source length only when the selected
  operation and transport accept it. Unsupported or unknown fractional
  duration support leaves an unresolved handoff, not a rounded request.
  Offer an unselected source-preserving edit route or a specifically approved
  derivative after checking current requirements; never silently switch routes.
  Measure returned picture and audio without silently correcting a mismatch.
- **Fallback plan B: full-frame edit.** If the output keeps the source's
  people, clothing or location, propose the edit task type the live tool
  accepts for Seedance 2.5 under the caller's authorization and write the edit variant in
  [recast grammar](recast-grammar.md#plan-b-full-frame-edit-variant).
  Its scope sentence is "replace all subjects and the environment", always
  followed by the per-subject mapping. Edit mode locks duration and aspect
  ratio to the source and prefers 1–5 reference images.
- An explicit `reference` task type is a needs-based alternative only when
  recorded capability evidence confirms it and the caller authorizes that
  additional test. Do not mandate a second test before plan B.

Resolve the live tool's accepted parameters and model ID before writing
parameters; do not assume a `seed` parameter exists. Check the extension operation’s input support before extending a recast take.

## Procedure and reference loading

1. **Route check.** Confirm the request is a recast, not a region edit.
2. **Gates and intake.** Measure source timing and keep
   the full-span source with its audio without tail loss.
   Any adaptation follows [Source timing](#source-timing).
3. **Source analysis.** Load the subject map, or inspect the source yourself.
   Build the disposition table and per-cut presence.
   Read [multi-subject mapping](multi-subject-mapping.md).
4. **Reference budget.** Count distinct subjects, views and total images; warn
   or split per rule 5. Enabled preparation counts N supplied references plus
   one selected generated still downstream. Check both complete combinations
   before dependent generation. Register/generate/inspect/select the still
   within authorized scope, or reuse a matching selected still.
5. **Prompt.** Assemble the template in
   [recast grammar](recast-grammar.md). Add guards from
   [guards and failures](guards-and-failures.md), a look from
   [style presets](style-presets.md), and the selected audio intent
   from [audio and lip-sync](audio-and-lipsync.md).
6. **Package.** Return bindings, dispositions, prompt, route, parameters and
   ladder rung to the caller for prompt-review and submission.
7. **QA after generation.** Apply the QA checks in
   [guards and failures](guards-and-failures.md), preserve the audio
   without hiding timing mismatches, and run the lip-sync checks when
   someone speaks on screen. Inspect the full span, including final words,
   audio tails and cut boundaries, before selection or promotion.

Load only the references the request needs. A stylized medium such as
claymation or toy miniature may also use the `seedance-animation-styles`
recipes by name; the six-part formula and reference syntax stay with
`seedance-prompt`. A shared subject map comes from [Source analysis](source-analysis.md).
These are composition hints; this mode does not load sibling skills.

## Submission boundary and failure behavior

The caller owns production authorization, the exact request preflight, the
hash-bound prompt review, the task registry and submission. This mode returns a
prompt package and never submits, polls or deletes tasks. Missing gates,
unapproved references, unresolved subject-map ambiguities or an unconfirmed
route remain open items in the package; a draft or technical success does not
establish approval. A provider rejection is evidence to diagnose (rule 4).

When the output fails QA, record the locked decisions, the one requested delta
and the observed failure, then change only one of prompt wording, reference
bundle or route per retry.

## Checklist

- [ ] Request is a recast; single-element swaps and same-cast restyles routed
      to [Object swap](object-swap.md) and [Restyle](restyle.md)
- [ ] Full fractional source timing inspected: duration, fps, frame count,
      timestamps, ratio, audio, cuts, SHA-256; final word and tails kept
- [ ] Any timing derivative has current requirement evidence, explicit user
      adaptation approval, separate span/hashes, timing delta and audio effects
- [ ] Source bound as `@Video 1`; audio preserved with capability-verified handling
- [ ] Each character reference has a selected view and role
- [ ] Subject map ambiguities resolved, or own inspection covers every cut
- [ ] Every visible source subject and swappable object has a disposition
- [ ] Each mapped subject has an observable descriptor (position, clothing, action)
- [ ] References approved, hashed, one image per view, ordered and role-bound
- [ ] Reference count within recommended range, or warning and split proposed
- [ ] Motion Authority names what `@Video 1` supplies and excludes its appearance
- [ ] Guards: exact people count, wardrobe only from references, residual originals
- [ ] Style block present; no overlay text, captions or legible signage requested
- [ ] Audio route recorded, with lip-sync QA when someone speaks on screen
- [ ] Full-duration native Draft first; any extra partial probe is optional
      and explicitly approved, recorded separately and not delivery
- [ ] Independent audio timing measured; no automatic padding, truncation or `-shortest`

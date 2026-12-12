---
name: byteplus-katana
description: >-
  Plan a multi-shot reference edit rebuilt with the user's own characters,
  products or clothing. Preserve measured cuts, motion design and timing, and
  plan targeted segment fixes. Excludes direct-reference adaptation, single
  clip edits and generation.
---

# Reference Edit Rebuild

Use the **measured reference** for shot order, timing, transitions and motion
design. The user's assets determine who and what appears. Route moving
photographic subjects to footage and posed cutouts or graphics to layers.
Plan type and effects as editable HyperFrames layers. In inspiration-only
work extract the grammar and leave out source identities, taglines, typography
and trade dress.

This planning skill returns a Rebuild Plan. It never calls MCP, the Ark API
or generators. The caller supplies media inspection and measurement evidence,
executes approved steps and brings back results for refinement.

## Boundary

| Need | Use |
| --- | --- |
| Same edit structure and motion design, new subjects, per-segment control and targeted fixes | this skill |
| Authorized source-video adaptation, direct reference or explicit storyboard | `template-factory` |
| One clip, keep performance and camera, rebuild cast and world | `seed-genjutsu` (motion-recast mode) |
| One clip, replace one named element, keep source pixels | `seed-genjutsu` (object-swap mode) |
| One clip, same cast in a new medium | `seed-genjutsu` (restyle mode) |
| One static exact graphic | `html-graphic-render` |
| Animated composition, timeline, keyframes, render | `hyperframes` skills (this skill plans, they build) |
| One shot prompt | `seedance-prompt` |
| A still image of a character speaking supplied audio | `omnihuman-prompt-20` |

Choose this skill when the deliverable is a **multi-shot edit** that must keep
the reference's cut structure. If the reference is a single take of 30 s or
less and nothing else needs to be kept, recast or swap is simpler.

## Input contract

- **Reference edit**: an uploaded file or a link to the media file itself. A
  social profile or page URL is not a reference; acquire the file first. Record
  source, SHA-256, duration, fps, aspect ratio and audio presence.
- **Assets**: up to five photos, clips or approved elements of characters,
  products or clothing, each with a role and SHA-256. More than five needs an
  explicit user decision recorded as a plan limit.
- **Instructions** (optional): priorities such as a hero product shot, an
  element to keep unchanged, platform, length, new script lines and version count.

## Output contract

A **Rebuild Plan** returned to the caller:

1. `edl.json` summary: segments with start, end, cut type, cut driver, shot
   size, camera, subject slots, motion inventory, text and speech events, and
   beat or word alignment ([EDL contract](references/edit-decision-list.md)).
2. Slot map: every visible reference subject mapped to an asset, removed or
   kept as an extra ([slot assignment](references/slot-assignment-and-refinement.md)).
3. Route table: one production route per segment with the measured reason
   ([segment routing](references/segment-routing.md)).
4. Setup list: the distinct footage setups the generated or recast segments
   need, each with the segments it serves and its take duration.
5. Audio route: keep, replace, dialogue or silent, per part.
6. Generation windows, draft resolution, version count and cost estimates when known.
7. Refinement ledger with hashes, ready for targeted fixes.
8. Handoff gates under the [production policy](../../contracts/production-policy.md).
   The caller freezes each generation-bound prompt, runs inline preflight
   (plus `prompt-review` in strict mode or when requested), satisfies required
   rules and registers with `prepare_request.py --register` before submission.
   A Studio project renders the final cut. Existing pre-Studio projects retain
   their canvas checkpoints.

## Workflow

1. **Intake.** Record the selected media and any use limits the brief gives for
   the footage, music or speech. Obtain a usable copy before measuring the edit.
2. **Measure before describing.** Build the EDL from measured cuts (ffmpeg
   scene detection), picture duration and a frame strip, then add model
   analysis per segment. Measured times win over described times.
3. **Cut driver.** Find what each cut follows. Music: extract beat and
   downbeat times and attach each cut to the nearest beat with its offset in
   milliseconds. Speech: transcribe with word timings (`speech_to_text`) and
   attach each cut to its word or phrase boundary. Action: tie the cut to the
   measured action peak (a pour landing, a door closing). None: keep the
   measured durations as the timing authority. Record the driver per segment;
   edits often switch drivers.
4. **Slot assignment.** Map reference subjects to assets. Every visible
   subject gets a disposition. Prepare each asset as a layer (cutout with
   alpha, crop, safe margins) and assign the selected references to their subject slots.
   When a person or wardrobe asset cannot fill a layer as it is (a flat-lay
   where the reference shows the outfit worn), plan a `derived_still` for that
   slot. A product shot from the wrong angle is never redrawn: ask for or
   acquire an authorized packshot, or reframe the layer around the supplied
   angle.
5. **Motion inventory.** For each segment, list the reference's motion design
   as animatable properties: position, scale, rotation, opacity, mask reveals,
   easing, parallax, type animation, shape and gradient behavior, camera-like
   moves and transitions, with timings. This is the template the layers
   inherit. Use the [treatment vocabulary](references/treatment-vocabulary.md)
   for common treatments and their HyperFrames equivalents.
6. **Route each segment** with the [segment routing and setup rules](references/segment-routing.md).
   Record the primary route, any prerequisites or treatments, the deciding
   signals and the setup/window assignments. Reuse matching takes without
   merging distinct shots. Keep the measured EDL as the cut authority.
7. **Audio decision.** Follow the brief for each source audio layer. If the user
   identifies a track they cannot clear or whose origin is unknown, leave that
   track out of the rebuild and propose replacement music against the measured cuts.
   Continue with the selected picture. A change to the soundtrack needs user scope.
   Native generated sound is sufficient unchanged when supported. Use
   `generate_audio: false` only for explicit silence, an exact supplied master
   or explicitly selected post sound. Speech-led segments with new lines use
   the `dialogue_sync` route.
   New lines change speech lengths, so once the final voice track exists,
   re-time those segments from its word timings, record the re-time as a user
   change and treat the re-timed EDL as the cut authority from then on.
   A segment that needs its own sync sound (a meme reaction, a pour, a door)
   gets an explicit choice of native or post sound rather than a silent
   default.
8. **Plan draft selection.** For each new Seedance 2.5 shot require
   `resolution: "480p"` and boolean `draft: true` in every review mode.
   Promote selected drafts by `draft_task_id` to a supported resolution under
   the project approval mode. Re-check each promoted shot, because the final
   render is a new picture, not an upscale of the draft. Estimated and
   confirmed costs stay separate when known; missing estimates do not block.
9. **Hand off** the plan with its gates (output item 8). After takes exist,
   run the assembly check below and keep the refinement ledger current.

## Hard rules

1. **Follow the source role.** If the brief asks for inspiration only, extract the editing grammar without binding the footage. Carry a selected source only into the parts it is meant to control.
2. **The cut grid lives in the assembly.** Seedance stretches or shifts dense
   timelines, so cut times are enforced when the takes are trimmed and
   assembled, not promised in a prompt. Never claim a generated clip hits a
   cut time; measure it and retime in the edit. Never cut mid-word on a
   speech-driven segment.
3. **Route by what the segment shows.** Footage segments get footage; posed,
   graphic and packshot segments get layers. A 0.4 s segment is never its own
   generation: generate its setup at natural duration and cut it. A long take
   is generated at its own length within the live range, not chopped into
   short shots. Do not compress the plan into an unsupported duration. Any
   footage route with a readable product label in frame also takes the
   `label_composite` treatment.
4. **Exact graphics are deterministic.** On-screen text, UI, logos, captions,
   labels and number counters are rendered with HTML/HyperFrames. Keep
   generated footage text-free, including a reference's burned-in captions.
   Never use Seedream or Seedance to reproduce a supplied product photo or a
   readable label; place the real pixels (the `label_composite` route).
5. **Every visible subject has a disposition**: mapped, removed or kept extra.
   Never write "replace everyone".
6. **Identity from approved elements only.** Real brands, logos and packshots
   come from authorized downloads before any Seedream fallback. Use the selected presenter image or footage in the role supported by the operation.
7. **Refine by segment.** A correction invalidates only the segments it
   touches and their dependents. Unchanged takes keep their hashes and are not
   resubmitted.
8. **One submission owner.** Never submit the same paid segment twice.
   Keep task IDs and reconcile ambiguous submissions before retrying.
9. **Deliver source with the render.** A motion-layout rebuild ships the
   HyperFrames project beside the render so segments stay editable; generated
   takes are flat clips and are labeled as such.
10. **Finish follows the reference.** Add grain, vignette, flashes or an RGB
    split only when the reference shows them, as HyperFrames layers. Keep
    generated takes in their original colours; no grade by default.

## Assembly check

Before delivery, compare the assembled edit with the EDL:

| Check | Pass condition |
| --- | --- |
| Shot order | Same sequence of segments |
| Cut times | Each cut within 2 frames of the EDL (the re-timed EDL after a new script), or a recorded reason |
| Cut driver | Beat cuts within their recorded offset; speech cuts on word boundaries with no clipped words; action cuts on the action peak |
| Subject slots | Each slot shows its assigned asset, no residual reference subject |
| Text events | Appear at EDL times, exact copy, legible at thumbnail size |
| Dialogue | Words match the approved script by transcript, mouth follows speech, speaker matches the selected voice |
| Audio | Route matches the selected audio plan, no baked music or speech in silent routes |
| Motion | Easing, travel and timing of each layer match the motion inventory within tolerance |
| Layer fidelity | Supplied photos and labels are unaltered pixels, cut cleanly, no halos or stretched edges |
| Duration, ratio, fps | Match the reference unless the user changed them or a recorded re-time did |

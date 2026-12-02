# Object swap

Mode reference for [Seed Genjutsu](../SKILL.md). The entrypoint's selected
scope and current workspace contracts take precedence over these recipes.
Internal mode links load guidance; they do not invoke another skill.

**Prompt-only:** return a provisional prompt with proposed references and
unresolved source facts or execution settings. Do not invent inspection or
approval. This scope needs no uploads, production locks, dependent asset
generation or production-state writes; QA and submission steps apply only
to separately authorized production.

Object Swap changes **one named element** in existing footage and keeps the
rest of the shot as filmed. `@Video 1` is the sole editing master; one or more
reference images define the target's appearance. Character-class swaps default
to [scene-image preparation](scene-image.md): an individual identity view plus
a selected Seedream 5.5 still placing it into an actual source frame. Explicit
off keeps the direct-view recipe. The still guides scene appearance only;
source motion/camera and target identity remain authoritative.

## Boundary

| Need | Skill | What survives from the source |
| --- | --- | --- |
| Replace one character, outfit, product, prop, object or the location | this mode | Preservation target outside the swapped element |
| New cast and world doing the same performance | [Motion recast](motion-recast.md) | Motion, camera and timing only |
| Same shot redrawn in a new visual medium | [Restyle](restyle.md) | Content, layout, motion and camera; the look changes |
| Added creature, effect, weather, relight, or a background rebuild that relights the subjects | [VFX edit](vfx-edit.md) | Everything except the edit |

Swap one element class per request. Two unrelated changes run as two sequential
swaps with inspection between them. When most of the frame changes, the job is
a Motion Transfer.

A progressive or partial change inside one new shot (an outfit that changes
only on the part of the body that has crossed a line) is not an edit of kept
footage. It is a pure reference-to-video generation with the stages written by
timestamp and body part; compose with `seedance-pacing-presets`, which words
that pattern.

## Swap classes

| Class | Target reference | Typical scope |
| --- | --- | --- |
| Character | Selected character views | One person replaced; others kept |
| Outfit | Garment packshot, flat-lay or mannequin view | One garment on one person |
| Product | Official or authorized packshot | One product, including grip and labels |
| Prop or object | Prop sheet view | One object, including its path and contacts |
| Location | Location sheet or plate | Environment behind kept subjects |

## Input and output contract

Input:

- A source clip inspected per the
  [video-to-video inputs contract](../../../contracts/video-to-video-inputs.md):
  duration, frame rate, ratio, audio streams, cuts, SHA-256.
- The source with its audio preserved under the same contract.
- One approved target element with hashes. Use the selected character view or product reference per
  [element identification](../../../contracts/element-identification.md).
- For enabled character swaps, actual source-frame lineage and a selected scene
  image, or explicitly pending slots in a provisional two-stage prompt handoff.
- An optional `subject_map.json` with `status: ready`.
- Audio requirements, including any explicitly requested sound change.

Output: a swap prompt package with ordered `@Video 1`/`@Image N` bindings,
roles and hashes, the five-part contract facts, contact windows, the prompt,
parameters, the audio route, and the test-ladder rung.

## Hard rules

1. **State the five-part contract**: identification, object count, Timeline
   Inheritance, residual-original guard and preservation. Read
   [swap contract](swap-contract.md).
2. **Bind the character view** to the selected image role and keep the source performance.
3. **Preserve audio unchanged**, per the
   [video-to-video inputs contract](../../../contracts/video-to-video-inputs.md#audio-preservation).
   Native audio is sufficient when supported; no mute/extract/mux pass is required.
4. **Reference budget**: 1–5 target images, one view per image, no collage.
   Several views of one target state that the output contains only one.
   Enabled character swaps reserve `@Image 1` for identity and `@Image 2` for
   the selected scene still. Additional target views start at `@Image 3`.
   Count the scene and every target view in current simultaneous-role limits;
   the recommended view budget is not live capability evidence.
5. **No baked text.** A label printed on a product is part of the product;
   captions, taglines, CTAs and end cards are added in post.
6. **Test ladder**: follow the workspace draft policy with currently supported
   parameters. Propose a contact-window probe for a difficulty in the current
   source or result, with user approval for its selected span. Every new test
   uses `resolution: "480p"` and boolean `draft: true`; promote the selected
   native Draft after review. Resolve schema or transport conflicts without
   falling back to plain 480p. Re-check final audio and picture. Prior runs are not gates.

## Route and parameters

Seedance 2.5 edit, through `seedance_create_task`:

- `videos`: the source as `@Video 1`, first in order (see the
  [video-to-video inputs contract](../../../contracts/video-to-video-inputs.md)).
- `images`: target views and, for enabled character swaps, the selected scene
  still as supported reference images in declared binding order. Verify both
  complete stage combinations before generating dependent assets.
- `omni_reference_task_type`: `edit`. Seedance 2.5 does not accept
  `edit_video`. Confirm the accepted value from current capability evidence for
  the case at hand.
- Preserve source ratio and duration; omit those parameters only when the current
  edit schema locks them to the source.
- `generate_audio` follows the capability-verified audio route; `watermark: false`, `resolution: "480p"` and boolean
  `draft: true` for every new test; final requests promote the selected Draft.

Resolve the live tool schema and model ID before writing parameters.

Preserve the original source and full timeline. Any trim, padding, rounding or
retiming needs current capability evidence and user approval for that specific
change. Explain alternatives when the selected route cannot accept the source
unchanged. Record approved derivatives, source spans, hashes and audio
consequences; preserve independent picture and audio spans. Measure
returned timing rather than relying on a frame-count recipe.

## Procedure

1. **Route check.** One element class changes; everything else is kept.
2. **Source intake.** Inspect and retain the source with its
   audio ([video-to-video inputs](../../../contracts/video-to-video-inputs.md)).
3. **Facts.** Copy descriptors, counts and contact windows from the subject map,
   or inspect the source and record them. Uncertain facts stay open questions.
4. **Target.** Confirm the approved element and hash.
   For character swaps, follow [scene-image preparation](scene-image.md):
   writing-only returns two prompts and a pending scene slot; authorized
   execution prepares and selects the scene before rebinding the video request.
   Explicit off skips only this stage, not source/target checks.
5. **Prompt.** Fill the class template in
   [swap templates](swap-templates.md).
6. **Package.** Return bindings, facts, prompt, parameters, audio route and rung
   to the caller for prompt-review and submission.
7. **QA and audio.** Run [swap QA](swap-qa.md), including actual
   audio and sync. Apply audio edits only within explicit user scope.

The canonical 2.5 edit blocks and face-protection lines come from
`seedance-prompt` and [VFX edit](vfx-edit.md); a source subject map comes from
[Source analysis](source-analysis.md). These are composition hints; this mode does not load
sibling skills.

## Submission boundary and failure behavior

The caller owns production authorization, request preflight, hash-bound prompt
review, the task registry and submission. This mode never submits, polls or
deletes tasks. Unselected target views or open
contact-window questions remain open items in the package.

A provider rejection follows the rejection rule in the
[video-to-video inputs contract](../../../contracts/video-to-video-inputs.md#provider-rejections).
When a take fails QA, record the locked decisions, the one requested delta and
the observed failure, then change only one of wording, reference or route per
retry.

## Checklist

- [ ] One element class changes; recast and restyle requests routed elsewhere
- [ ] Source inspected and hashed
- [ ] Original timeline preserved; adaptations have current evidence, user
      approval and separate derivative records
- [ ] Source bound as `@Video 1`; audio preserved with capability-verified handling
- [ ] Original identified by observable descriptors and first appearance;
      hands named by anatomy and frame side ("her right hand, frame-left")
- [ ] Object count stated for the whole video and per cut when it changes
- [ ] Timeline Inheritance clause present
- [ ] Residual-original guard phrased positively
- [ ] Contact and occlusion windows listed with approximate times
- [ ] Preservation list names faces, accessories, hands, camera and lighting
- [ ] Selected character target bound to the intended image role
- [ ] Effective character scene-image choice recorded; enabled still selected
      with current lineage/hashes, or clearly pending in a writing-only handoff
- [ ] Target reference states what to ignore in the image
- [ ] 1–5 target images, one view each
- [ ] Audio route recorded; sound changes explicitly authorized
- [ ] Ladder rung stated

# Restyle And Motion Visual Reference

Default preparation inside [restyle](restyle.md) and
[motion-recast](motion-recast.md): actual video frame, optional supplied
references, Seedream still, then original video plus supplied references and
the selected still. This visual hypothesis requires actual image/video QA;
it does not prove better fidelity or live provider support.

## Default And Scope

An absent handoff choice means **default-on**, `scene_image: on`.
`scene_image: on|off` is a workflow choice, not a provider parameter or new
saved preference. Explicit off, words-only or no-image-generation wins over
defaults and conflicting brief preferences. A words-only description of the
look is not an exclusion unless the user restricts image preparation.
A missing user image is not an opt-out. Preserve a valid confirmed brief
choice; invalid, null, empty or contradictory choices remain unresolved.

**Default-on is not authorization.** Production announces necessary
preparation and runs within existing authorization covering still and video;
respect explicit exclusions without repeating settled consent or adding a
financial gate. Creative approval and connected tools are not submit permission.
Prompt-only returns two prompt blocks and a pending selected scene still:
no uploads, extraction, generation, registration or production-state writes.
Analysis-only produces no image prompt or preparation. Missing execution
evidence does not block provisional writing.

Explicit off uses the direct mode recipe, omitting the still prompt and its
scene slot completely. Supplied images keep their approved roles. Unavailable
support is not an implicit off. Character swaps retain
[scene-image.md](scene-image.md) and its identity-first order; outfit, product,
prop, location swaps and VFX do not acquire this frame-first recipe. No SAM,
portrait registration or account-access prechecks are added.

## Inputs And Frame Lineage

| Image-stage binding | Input | Authority |
| --- | --- | --- |
| Image1 | Actual unmodified full source frame | Camera, framing, staging, pose intent, contacts, occlusions and depth at that moment |
| Image2+ | Optional supplied references | Explicit style, identity or scene attributes in declared order; use/ignore rules per image |

Choose a representative decoded full frame where relevant subjects and contacts
are readable, not necessarily the first frame. Retain original video, audio and
decoded frame; no automatic crop, repaint, retouch, reframe, composite, padding
or retiming. Document orientation and lossless decoding without changing geometry.
Record measured timestamp, `source_sha256`, `frame_sha256`, `frame_index`, PTS,
`time_base`, dimensions, extraction method and source-relative lineage.
Requested seek time is not measured decoded timestamp evidence. Missing or
contradictory lineage stays pending; no invented path, hash or inspection.
Boards, panels, grids, animatics, control boards and board-origin derivatives
remain forbidden conditioning even if approved or their labels were removed.

With no supplied references, the **approved brief defines the look**.
Restyle needs an approved medium; motion needs explicit target mappings and
appearance/world descriptions. Missing canon locks, unclear designs or
ambiguous targets stay pending: no guessing identity, anatomy, wardrobe,
brand facts, location or source facts. Ask for material decisions, not an
automatic upload or new character sheet. Frame-only synthesis does not bypass
[element identification](../../../contracts/element-identification.md).

## Authority By Mode

- **Restyle:** keep the same people, place and layout, identity cues, wardrobe,
  props and performance. Redraw every relevant surface in the approved medium.
  Style references supply style only: medium, palette, line, texture and light
  quality, not their subjects or composition. Identity anchors reinforce the
  same source identity; scene refs render the same place without changing
  geometry or importing props. Recasting or relocation needs its proper mode.
- **Motion-recast:** use explicit per-subject mapping and per-cut dispositions
  for every visible subject/object: named target, removal or retained extra.
  Group views of each target while retaining input order. Resolve ambiguous
  crossings, contact partners and presence before executable submission.
  Exclude donor identity, wardrobe and scenery where replaced; preserve only
  named source-content exceptions. A style reference never implicitly defines
  a target identity or replacement world.
- For replacements, target anatomy and wardrobe win over donor silhouette and
  outfit. A named keep-source-clothing lock changes outfit only, not identity
  or anatomy. Adapt pose to target proportions at uniform overall scale and
  original camera distance; joints and outline may differ while contacts,
  occlusions, depth and motion paths remain coherent. Do not stretch limbs,
  fit the donor silhouette, reveal hidden anatomy or enlarge into the foreground.
  Surface incompatible anatomy/contact requirements rather than deforming people.

## Capability Gate

Use Seedream 5.5 `dola-seedream-5-5-261028` for an unpinned still.
Preserve explicit image and video pins; surface conflicting image choices
before execution without rewriting them. Preserve historical job provenance.

Check **both complete simultaneous combinations before dependent assets**
or generation, including source-frame preparation and uploads. Bind current
evidence to exact model, operation, provider, transport and schema revision:

- Image stage: **1 + N images**, full source frame first, all N supplied refs
  after it with declared roles. Verify frame-only synthesis when N = 0.
  This is full-scene reference-led synthesis, not an assumed coordinate/mask
  edit or a first-input authority override. Check supported inputs, dimensions,
  ratios, counts and actual exposed parameters.
- Video stage: **original video plus N + 1 images**, supplied refs followed by
  selected generated still. Include every extra view in aggregate/per-modality
  counts, roles, representations, source duration/ratio, audio intent and
  conditional controls. Individually supported roles do not prove combined support.
- Verify native Draft/promotion independently under the selected
  [execution profile](../../../contracts/seedance-execution-profiles.md).
  Keep image sampling/count and review/approval modes under existing policy.

Prefer one opaque source-ratio full-scene still at supported 2K-scale dimensions.
Strict sampling or explicit requested count overrides the default. Verify
returned dimensions rather than assuming a size tier or cropping the output.
Keep model/parameters outside prompt text; do not invent API fields.

Unknown, unsupported or unavailable stages remain unresolved before either
stage: no silent downgrade, implicit off, dropped ref, first-frame substitution,
unapproved route/transport switch or paid probe. Offer alternatives for explicit
resolution. Supplied human references follow the current direct-input contract;
report an actual provider rejection, not speculative access questions.

## Still Prompts

Instantiate measured source facts and approved look only. Omit optional ref
lines when none exist, and retain PENDING facts in provisional writing.

### Restyle

```text
Generate one full-scene still in <approved medium>.
Image1 is the actual full source frame at <measured timestamp or PENDING>.
Keep <source people, identity cues, wardrobe, props, place and layout>.
Preserve framing, camera distance, scale, pose, contacts and occlusions.
<Image2+ role lines: selected style/identity/same-place attributes and exclusions.>
Style images supply medium, palette, line and texture only, not their subjects
or layout. Redraw all people, props, surfaces and background in <medium>.
Use <approved brief's look> when no references are supplied.
Honor <source/canon/text dispositions>; add no people, objects or new copy.
Return one full-scene image, not a board, collage or isolated cutout.
```

### Motion Transfer

```text
Generate one full-scene still of <approved target cast and world>.
Image1 is the actual full source frame at <measured timestamp or PENDING>.
It supplies camera distance, framing, placement, pose intent and contact anchors.
<Image2+ role lines map selected identity, wardrobe, scene or style to targets.>
<Explicit per-subject mapping: observable source descriptor -> approved target,
removal or retained-extra disposition; visible count and per-cut presence.>
Use only <approved brief's targets/world> where supplied images are absent.
Target anatomy and wardrobe win over donor silhouette and outfit except
<named source garment exceptions>. Adapt pose to the target's own proportions
at uniform overall scale and original camera distance; keep contacts,
occlusions and depth coherent without stretching limbs or inventing anatomy.
Do not carry donor identity or scenery into replaced content.
Honor <kept source/canon/brand locks>; add no unmapped subjects or overlays.
Return one full-scene image, not a board, collage or motion control.
```

## Video Binding And Prompt

| Video-stage binding | Input | Authority |
| --- | --- | --- |
| @Video1 | Original unchanged source video | Motion, camera, cuts, timing and mode-specific content locks |
| @Image1..N | Supplied selected references | Their declared appearance roles, same order as selected |
| @ImageN+1 | Selected generated full-scene still | Scene appearance only under approved brief and source/target locks |

With **no supplied refs, the generated still is @Image1**.
The raw source frame is not automatically included downstream. Image-stage
Image1 is not downstream Image1. Replace symbolic N with concrete counts,
omit absent roles and mark `PENDING selected scene still` until actual selection.

Add this block to the selected mode's grammar:

```text
[Generated Visual Reference Role]
@Image <N+1> is the selected full-scene appearance reference.
<Approved medium or mapped target cast/world, with correct supplied ref labels.>
It is not a first_frame, source master, mask or motion authority.
Original @Video1 controls moving performance, camera, cuts and timing.
Restyle retains source identities/place/layout; recast follows explicit target
mappings. Approved brief and selected references win over incidental artifacts.
The still cannot freeze pose, gaze, camera, parallax or event timing.
Keep the original audio unchanged under the existing scope.
```

Return separate ordered inputs, exact pins and supported/unresolved settings
for both prompt blocks. The generated scene is a distinct role, not an
additional style donor or identity view; do not apply the character Image2 slot.

## Authorized Production And Reuse

Adapt [the existing image lifecycle](scene-image.md#authorized-production-and-reuse)
for registration, persistence, QA and selection only, not character binding order.
Register a distinct image operation before submission with frozen prompt and
ordered hashes. Retain acknowledged IDs; reconcile ambiguous acceptance and
retrieve known outputs instead of generating duplicates.

**Provider success is not selection.** Save actual bytes/properties and output
hash. Inspect the still for mode-specific medium/content preservation or mapped
identity/anatomy/world, clothing layers, count, camera distance, scale, contacts,
occlusions, light and reference leakage. A failed or unselected still blocks
video use. Existing independent review/approval/count policies govern selection.

Reuse a **matching selected still** only when mode, source/frame and measured
timestamp/lineage, approved brief, mappings, wardrobe locks, refs/hashes/selections,
roles/order, exact prompt/params/model/operation/transport/schema, current
capability evidence, output hash and selection evidence match. Recheck current
both-stage combinations even on reuse; a filename or old success is insufficient.
Use existing immutable snapshots/manifests and decisions, not a new ledger.
Do not make the still's mutable selecting manifest its own upstream hash.

After selection, rebuild/review/register the video with current concrete
bindings. Follow full-source native Draft, selection, supported promotion and
final playback/listening under [execution](execution.md). Changes to mode,
source/frame/timestamp, brief, mapping, refs/roles/order, prompt, parameters,
model/evidence, output or selection invalidate dependent decisions and requests.
Changed creative bindings require a **new video Draft**, not old promotion.
Reselect/regenerate the still only if its own dependencies changed.
Retain historical assets, requests, task IDs, hashes and selections.
Serialize shared mutations; identical rows may share one matching selected still.

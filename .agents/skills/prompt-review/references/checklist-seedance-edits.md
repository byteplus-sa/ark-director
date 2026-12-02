# Seedance Edits Checklist

Edit, object swap, recast and restyle checks for Seedance 2.5 video-to-video
work, plus the shared video-to-video input items. Apply the universal items in
[the index](review-checklists.md#universal--all-prompts) first.

## Seedance 2.5 edit (video-to-video)

Source skills: `seedance-prompt` (editing) + `seed-genjutsu` (vfx-edit mode) (2.5 section).

Apply the universal items first, then this section. Mark N/A any item
whose feature is absent (no references → skip material mapping).

### Editing task

1. `[Edit Goal] Edit @Video 1 …` present and one-sentence; submit with
   `omni_reference_task_type="edit"` (2.5 values: `auto | reference | edit |
   extend` — `edit_video` is 2.0-only and is rejected).
2. `[Source Video Role]` declares `@Video 1` as the sole editing master and
   lists what it defines (subjects, scene, actions, camera, event order).
3. `[Target Material Role]` (or `[Target Reference Role]` in an object swap)
   present iff references are used: each `@Image N` mapped to one target, and
   the image's unowned content excluded ("Do not use its background/people").
   Exempt what the target class owns: a character reference owns its person, a
   location reference owns its background. An enabled character scene still
   owns scene appearance only, not identity, motion or camera. Use selected
   individual character views rather than conditioning on sheets or boards.
4. `[Edit Scope]` states what changes and, for what must not change, a positive
   "exactly one <subject>, in open view at <position>" count.
5. `[Content to Preserve]` lists identity/motion/timing/camera/lighting to keep.

### Preservation locks (only where MUST PRESERVE says so)

6. Quantity: "Exactly one <subject>, in open view at <position>." Do not name
   extra copies (`prompt.exact_counts`).
7. Non-reaction (when the subject must not react): "…facial expression, gaze,
   and gestures remain exactly as in @Video 1; only <the changed thing>
   re-animates."
8. Grounding: "…naturally grounded — no cut-out edge, no halo; rim light
   matches the key direction."
9. Face protection (any preserved face): "real human skin with pores and
   catchlights — never waxy, smoothed, or warped."

### Audio / lip-sync

10. New dialogue in `{}` with language + regional variety + delivery style +
    speaker; lips directed to the NEW words. CJK punctuation: `……` not `——`.
11. Same-content contract (language swap): target `{}` line is the source line
    translated, no paraphrase/omission.
12. Diegetic audio only; SFX in `<>`, music in `()`; no non-diegetic score.

### Camera (only when the edit intentionally re-stages the camera)

13. One or two coherent camera moves when re-staging is intentionally requested;
    use semantic cues and add numeric timing only for requested or critical
    synchronization. Expand uncommon terms (orbit: direction + parallax).
    Apply the camera-direction item of the [Seedance 2.5 checklist](checklist-seedance-25.md#shot-plan-and-structure).
14. Camera-move items are N/A when the edit must preserve the source camera.

### Change contract

15. Flag only breakage of MUST PRESERVE or a quality defect in the change
    description — never an item the user explicitly asked to change.

### Object swap (only when one named element is replaced)

Source skill: `seed-genjutsu` (object-swap mode). Review audio items against the actual
sound requirements and verified capability; do not impose a silent/post route.

16. **Residual original (`swap.residual_original`).** The original object is
    identified by observable descriptors (position, colour, material, who holds
    or wears it) and a positive guard states that it is fully replaced in every
    frame and only the target appears. A missing guard or a vague original
    ("the product") is a MAJOR finding.

17. **Count and Timeline Inheritance (`swap.timeline_inheritance`).** The prompt
    states the target count for the entire video (and per cut when it changes)
    and a `[Timeline Inheritance]` clause: the target inherits every
    appearance, motion, occlusion and exit of the original, including timing,
    duration, path and speed changes. Missing either is MAJOR.

18. **Contact and preservation.** Each grip, mouth contact, occlusion and
    set-down window is listed with its approximate time; unmodified hands,
    faces, accessories and source mouth performance stay under preservation
    locks. Character swaps replace identity/build/wardrobe, not the performance;
    retain source clothes only when explicitly requested. Swapping
    several people or the whole cast belongs to the recast section below.

19. **Video-to-video inputs.** Apply the shared items under
    [Video-to-video inputs](#video-to-video-inputs-swap-recast-restyle).

20. **Character scene preparation.** Character-class swaps default on; explicit
    off removes the stage without an invented dependency. Review the separate
    image-stage bindings (Image1 character, Image2 actual source frame) and
    video-stage bindings (Video1 original, Image1 identity, Image2 selected scene).
    Count every image in the supported simultaneous video combination before
    dependent generation. Missing support stays unresolved, not an implicit off.
    Prompt-only work may retain pending lineage and scene slots without execution.
    Actual scene selection checks target anatomy, clothing exceptions, scale,
    contacts and occlusions. Source motion, camera and timing override the still;
    identity overrides scene appearance. Changed inputs invalidate dependent
    reviews and selections. No SAM, first-frame substitution or source mutation.

---

## Seedance 2.5 recast (motion transfer)

Source skill: `seed-genjutsu` (motion-recast mode).

Apply the universal items and the [Seedance 2.5 reference items](checklist-seedance-25.md#references)
first, then this section. A recast keeps the source clip's motion, camera path,
framing changes, cuts and timing, and rebuilds cast, wardrobe, product,
location and style from approved target references or text/canon, honoring
named source-clothing locks. Mark N/A any item whose feature is absent and
record why.

### Motion authority

1. **Motion excludes appearance (`recast.motion_authority`).** The prompt limits
   `@Video 1` to motion, pose sequence, screen positions, camera path, framing,
   cuts and timing, and assigns faces, hair, wardrobe, products, location,
   palette and style to approved target references or text/canon, except for
   named source-clothing locks. A motion video with no appearance exclusion
   reproduces the source look; that is CRITICAL. The operation and task type
   match the recorded mode decision and capability evidence (`model.supported_mode`).

2. **Inherit, don't restate.** Only the inherited attributes are named; the
   prompt does not re-describe every source action, which conflicts with the
   motion video (Seedance 2.5 video reference inheritance).

### Subjects and mapping

3. **Every subject has a disposition (`recast.subject_disposition`).** Each
   visible source subject is listed exactly once as mapped (to an approved
   referenced target or approved text-defined incidental target), removed, or
   background extra, and the list agrees with the source inspection or subject
   map per cut. Missing required canon remains unresolved and blocks execution;
   an approved incidental text target alone does not require an image.
   An unlisted subject, or an unresolved ambiguity carried into the prompt,
   is CRITICAL.

4. **Unambiguous mapping (`recast.mapping_unambiguous`).** Each mapped subject
   is identified by observable descriptors (screen position, clothing, action)
   and bound to one approved target: selected identity views with explicit
   `@Image N` roles, or approved text/canon when there is no supplied target image.
   Blanket wording ("replace everyone", "the people", "@Images 1–4 are the cast")
   or one identity reference serving two subjects is CRITICAL. Several views
   of one subject state that the output contains only one of them
   (`references.ordered_bindings`). A style or location reference does not
   implicitly define identity. The generated full-scene still supplies
   appearance only for the mapped cast; it is not an identity reference and
   cannot replace explicit target mappings or required canon.

### Guards

5. **Accessory bleed and extra people (`recast.guards`).** Each target wears
   only the wardrobe and accessories in its approved target references or
   text/canon, except for named source-clothing locks. Those locks change
   outfit only, not target identity or anatomy. Source glasses, jewellery,
   hats and bags are named where they must not carry over. The
   person count per cut is stated, background extras are given as a count or
   density, and no additional people appear. Missing either guard is MAJOR.

6. **Audio route (`recast.audio_route`).** Preserve source or native audio
   unchanged when supported. Record explicit silence, exact masters or audio
   edits only when requested. Verify actual sound and lip sync where relevant;
   missing capability evidence stays unresolved, not a silent/post default.

7. **No overlay text.** No captions, taglines, CTAs, end cards or readable brand
   copy are requested (`video.text_free`). Source on-screen text has a stated
   disposition (removed or replaced by a plain surface); overlay copy is added
   in post.

### Limits and rights

8. **Reference counts.** Within hard limits (≤ 30 images, ≤ 10 videos, ≤ 10
   audio) and the recommended range: 1–8 image subjects and one motion video.
   Exceeding a hard limit is CRITICAL. More than eight mapped subjects, or
   references above the recommended range, is MAJOR unless the
   prompt records the trade-off; suggest splitting into shots and assembling.

9. **Video-to-video inputs.** Apply the shared items under
   [Video-to-video inputs](#video-to-video-inputs-swap-recast-restyle).

### Video-to-video inputs (swap, recast, restyle)

Shared by the object swap items, the recast section and the restyle section.
Policy: [video-to-video inputs](../../../contracts/video-to-video-inputs.md).

V1. **Audio preservation (`v2v.audio_preservation`).** `@Video 1` is the recorded
    source with its hash. Audio handling follows verified operation support
    and explicit user scope; no muted-input, extraction or mux is required.
    Native audio is sufficient unchanged.

V2. **Reference roles (`v2v.virtual_portrait_identity` for library assets).**
    Use the direct image or video input accepted by the operation for the
    selected subject, including real people. Apply the library-asset rule only
    for an explicitly selected library asset. Verify its usable status and
    project, and record its source hash and ordered reference role.

V3. **Provider response.** Stop and report a rejected request. Preserve its
    input and request ID. Never modify or re-route the input to bypass the block.

V4. **Restyle/motion visual preparation.** Apply
    [visual-reference.md](../../seed-genjutsu/references/visual-reference.md)
    when enabled: full source frame Image1, optional supplied Image2+ in the
    still stage; original video, supplied Image1..N and selected scene ImageN+1
    in the video stage (Image1 if no supplied refs). Missing user images are
    not off; approved text defines the look without inventing targets/canon.
    Check both complete combinations, frame lineage and actual still selection.
    Prompt-only uses two blocks/pending evidence; default-on is not permission.
    Explicit off/words-only/no-image-generation removes the still dependency.
    Scene appearance never becomes first_frame, identity source, mask or motion
    authority; source/target locks win. Changes invalidate dependent reviews
    and native Draft promotion. Character binding order stays separate.

---

## Seedance 2.5 restyle

Source skill: `seed-genjutsu` (restyle mode).

Apply the universal items, the [Seedance 2.5 reference items](checklist-seedance-25.md#references) and,
for the edit route, Seedance 2.5 edit items 1, 2, 4 and 5. Edit item 3 is
replaced by restyle item 3 (`[Style Reference Role]`, `[Identity Anchors]`);
edit item 9 is N/A because the photoreal face line contradicts drawn and
crafted styles (use it only for a capture look); edit items 10–12 are reviewed
against actual sound ownership and are N/A for explicitly silent work.
A restyle keeps the source's subjects,
layout, actions, camera, cuts and timing and changes only the rendering
medium. Mark N/A any item whose feature is absent and record why.

Detailed checks apply in strict mode or an explicitly requested review, not
routine default preflight. Resolve applicability by the exact selected model
and operation before applying route heuristics. Unknown feasibility stays
unresolved and blocks execution; prompt-only text can still be reviewed.

1. **Content preserved (`restyle.content_preserved`).** The prompt pins the
   subject count, observable subject descriptors with identity cues, key props
   and set layout from the content inventory, and keeps poses, camera, cuts and
   timing with `@Video 1`. Introducing, removing or replacing a subject is
   CRITICAL; that request belongs to Object Swap or Motion Transfer.

2. **Medium lock.** One style applies to people, props, set, sky and effects,
   and nothing is left photographic unless the style is a capture look. A
   partial or conflicting style block is MAJOR.

3. **Style-only reference (`restyle.style_reference_only`).** Style and
   same-place environment imagery are optional. An explicitly words-only
   full-frame restyle is valid on the off branch. Default full-scene preparation
   is a distinct appearance role, not a style donor or environment-only plate.
   Review each selected style image only when present. Each style image
   supplies only medium, palette, line, texture and light quality and excludes
   its subjects, layout and characters. A style image without that exclusion
   is MAJOR. Studio, artist or franchise names, or frames from copyrighted
   productions, are CRITICAL.

4. **Identity anchors.** Use a selected reference in a supported role, match its look to the target
   medium, and map it to the source subject by observable descriptor.
   A photoreal anchor under a drawn or crafted style is MAJOR.

5. **Cadence and text.** Stepped styles state that beat poses still land.
   Source text surfaces become abstract shapes; no lettering is requested.

6. **Route and limits.** The operation matches the recorded route decision and
   current capability evidence (`model.supported_mode`). An unverified route
   remains unresolved, not an executable probe. An optional partial probe
   requires a bounded uncertainty, explicit approval of its span and additional
   generation scope; a denied probe is never a prerequisite or submitted.
   Preview controls follow the exact selected binding, retaining mandatory
   native 480p Draft for the covered legacy 2.5 bindings.
   Route A omits absent image roles and leaves the source timeline authoritative.
   Route B uses the full measured fractional source duration and ratio only
   where supported; unsupported timing remains unresolved, never rounded.
   Preserve frame count, decoded timestamps, playback speed, cuts, final words
   and independent audio tails and offsets. Any timing adaptation needs current
   requirement evidence and explicit derivative adaptation approval; a
   whole-frame intermediate does not authorize whole-second source retiming.

7. **Same place.** A restyle keeps the source's place: the background is
   described in the requested medium while its geometry, layout and parallax
   remain authoritative. Words-only same-place full-frame intent does not
   require an environment image or a photographic background.
   Naming a different location (a city street becoming a seaside village) is
   MAJOR unless the declared change contract asks for it; route a world
   replacement separately. Missing medium direction for requested background
   surfaces is a concrete prompt finding; absent imagery alone is not.
   Optional environment guidance must address a current bounded ambiguity,
   be selected and authorized, and exclude its people and extra props.
   Keeping subject and furniture positions is correct. An explicitly preserved
   photographic background is N/A for full-frame medium coverage.
   Actual photographic leftovers are output-QA evidence, not something to
   infer from words-only intent; report them and offer a scoped wording or
   supported-route repair without forcing an image.

8. **Video-to-video inputs.** Apply the shared items under
   [Video-to-video inputs](#video-to-video-inputs-swap-recast-restyle).

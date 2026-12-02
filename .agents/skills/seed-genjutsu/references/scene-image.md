# Character Scene Image

Use this preparation inside [object swap](object-swap.md) for **character-class
object swaps only**. Place the replacement character into an actual source
frame with Seedream 5.5, then use the selected still as an additional visual
reference for the original-video edit. It is a visual hypothesis to test, not
proof of improved fidelity. No SAM masking or tracking is introduced.

## Default And Scope

The effective handoff choice is `scene_image: on|off`, a workflow choice, not
a provider parameter or workspace-preference field. An absent choice is
**default-on**. Explicit user off wins; otherwise preserve the active brief's
confirmed choice. Invalid or conflicting choices remain unresolved.
Outfit, product, prop/object and location swaps and VFX remain unchanged.
Restyle and motion-recast use their separate default-on
[visual preparation](visual-reference.md), not this character recipe or order.

**Default-on is not authorization.** Analysis-only does not write or generate
image prompts. Prompt-only returns a **two-stage prompt handoff** with a pending
scene reference: No uploads, no generation, no frame extraction, no production
state or registry writes. Missing evidence does not block provisional writing.
For production, announce the still stage and execute only when existing
generation scope covers this preparation and the video. Respect explicit
no-image-generation limits; `approve_for_me` is not generation authorization.
Do not invent a new financial approval or repeat a settled scope decision.
Explicit off uses direct character references with no scene stage.
Unavailable support is not permission to skip the enabled stage.

## Inputs And Lineage

Stage one uses this order for reference-led image synthesis:

| Binding | Input | Authority |
| --- | --- | --- |
| Image1 | Approved individual character view | Identity, hair, body proportions, clothing and accessories |
| Image2 | Actual full source frame | Source camera, framing, placement, pose, environment and light |

Use a clean individual view, not a character-sheet grid. Select a representative
decoded frame where the named source subject and relevant contacts are visible;
it need not be the first frame. A face-only reference cannot establish unseen
build or wardrobe; ask for the missing view or label those facts unresolved.
Do not guess which similar subject reappears after an occlusion.

Preserve the original decoded frame, original video and audio unchanged.
Record its measured timestamp, decoded frame index, PTS, `time_base`,
`source_sha256`, `frame_sha256`, source-relative lineage, dimensions and
extraction method. Requested seek time is not proof of decoded timestamp.
Document orientation/decoding, not a silent crop, reframe, retouch or trim.
Do not bind storyboards, panels, animatics, control boards or board-origin
crops as either input or downstream scene reference. Missing source lineage,
selection or measurements stays explicitly pending, never fabricated.

## Capability Gate

Stage one is pinned to Seedream 5.5: `dola-seedream-5-5-261028`.
Preserve explicit conflicting image model pins and surface the conflict rather
than changing them. Preserve downstream video model pins; regular Seedance 2.5
is the unpinned workspace default, not a family-wide capability guarantee.

Check the full simultaneous input combination for both stages **before any
dependent generation**: exact model, operation, transport, schema revision,
roles, formats, dimensions, source duration, settings and total image count.
Stage one requires the two ordered image references above. Stage two requires
the unchanged original video, approved character view and selected scene image
together, plus any explicitly selected extra views. Individually supported
roles do not establish combined support. Additional target views follow the
scene at Image3 onward; update their binding labels and count them all.

Prefer one opaque full-scene still at source ratio and a supported 2K-scale
size; use verified explicit dimensions when ratio must be fixed. A size tier
does not guarantee returned dimensions. Use only fields exposed by the selected
tool, not copied raw API flags. This is reference-led synthesis, not a
structured coordinate/mask edit whose first image must be the editing base.
Resolve an incompatible tool operation rather than silently reordering roles.

Unknown support or unavailable Seedream 5.5 leaves execution unresolved:
no silent downgrade, unsupported role, implicit opt-out or substitute frame.
No automatic account, ACR, liveness or KYC prechecks and no paid capability
probes are added. Use direct human references under the current
[input contract](../../../contracts/video-to-video-inputs.md); stop on an
actual provider rejection and report its error and request/task evidence.

## Still Prompt

Keep model and parameters outside this prompt. Fill only supplied or inspected
facts and explicitly mark unavailable inputs:

```text
Create one full-scene still. Image1 is the replacement character and Image2
is the original source frame. Replace only <source subject: position, clothing,
action> with the character from Image1.
Image1 defines identity, hair, visible body proportions, clothing and
accessories. Ignore its background, pose and studio lighting.
Image2 defines the original scene, camera, framing, pose and placement.
Use uniform overall scale at the source subject's apparent camera distance;
keep contact anchors, perspective and depth ordering. Do not zoom or move the
character into the foreground to showcase them.
Target body proportions and clothing win over the source silhouette and outfit.
Adapt the source pose to that body; joint positions and the outer outline may
differ while physical contacts and occlusions remain coherent. Do not stretch
limbs, shorten legs or copy source anatomy to fit a silhouette.
Preserve each target clothing layer and accessory, including sleeve coverage,
unless the brief explicitly says keep source clothing: <named exception>.
Preserve <other people, props, background, camera framing and lighting>.
Match the source light direction, contact shadows and occlusions; do not reveal
hidden anatomy, duplicate characters or add overlays. Return one scene image,
not an isolated cutout, storyboard or collage.
```

Explicit keep-source-clothing direction replaces the clothing/accessory default,
not target identity or body proportions. Preserve literal source text and
unrelated features as a target, not a pixel-perfect promise; inspect the result.
If locked contacts conflict with target anatomy, surface the conflict rather
than deforming the character, other people or props.

## Downstream Authority

After actual inspection and selection:

| Binding | Input | Authority |
| --- | --- | --- |
| @Video1 | Original source video | Sole editing master; motion, camera, placement, cuts and timing |
| @Image1 | Same approved character view | Identity, body proportions and brief-led clothing |
| @Image2 | Selected generated scene still | Scene appearance only, subordinate to video and identity locks |

The source frame used as image-stage Image2 is not downstream @Image2.
Do not promote the scene still to `first_frame`, a mask, editing master,
source clip or motion authority. Its frozen pose cannot freeze the moving
performance. Image1 wins identity/anatomy/clothing conflicts; Video1 wins
motion, camera, placement and unrelated content. Ignore incidental scene-still
artifacts outside the replacement. Use the [character template](swap-templates.md#character-swap).
Audio stays under the original scoped contract; this step adds no mute,
extraction, bed, mux, padding or retiming.

In prompt-only work, provide the still prompt and downstream prompt with
`@Image2: PENDING selected scene still`, input lineage or missing slots, the
exact image pin, selected video model, separate supported/unresolved settings
and concise QA criteria. No nonexistent image path, hash or selection is
invented. Provisional prompts are not executable requests.

## Authorized Production And Reuse

1. Confirm scoped authorization and both stages' complete capabilities.
   Reuse a matching selected scene when its inputs, current hashes, timestamp,
   target view, subject, clothing policy, brief, model, operation, transport,
   schema revision, prompt and parameters match. Verify the actual output hash
   and selection evidence; a filename or provider success is insufficient.
2. Otherwise prepare the still request with the supported image tool under
   [routing](../../../contracts/routing.md). Apply independent `review_mode`
   and `approval_mode`, existing image sampling/count policy and required
   evidence. Register the image operation in the existing task registry
   before submission; freeze its prompt and ordered input hashes separately.
   Keep each acknowledged task/artifact ID, reconcile ambiguous acceptance,
   and retry retrieval of an existing artifact rather than duplicate generation.
3. Save and inspect actual candidates against both images: target identity,
   build and garment layers; source pose, camera, scale, contacts, occlusions,
   counts, shadows and unrelated content. Provider success leaves review, not
   selection. Select with the current approval mode and truthful hash-bound
   evidence. Respect user locks; an unselected or failed still blocks its use.
4. Rebuild and review the video package with that selected scene hash and
   ordered bindings, then register its distinct request. Execute the required
   full-duration native Draft, review/select, promote where supported and
   inspect the final under [execution](execution.md). Preserve full fractional
   timing, independent sound tails and prior outputs.

Changes to any upstream input, source/frame timestamp, target, brief, wardrobe
choice, model, parameters, prompt, roles, output or selection invalidate
downstream decisions, pending requests and supplied reviews that depend on the
old scene. Prepare a new version; retain historical hashes, IDs and assets.
Changed creative bindings require a new Draft, not promotion of an old one.
Batch rows may share a matching selected scene only for identical inputs and
direction; appoint one owner for shared generation and registry mutations.
Persist lineage and selection in existing manifests/decision mechanisms;
do not invent new mandatory project schemas or rewrite history.

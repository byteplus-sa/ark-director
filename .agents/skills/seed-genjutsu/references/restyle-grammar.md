# Restyle Grammar

Focused reference for [Restyle](restyle.md). Read [the entrypoint](restyle.md) for
routing, rules and caller responsibilities.

- [Authority split](#authority-split)
- [Route A: full-frame edit](#route-a-full-frame-edit)
- [Route B: reference](#route-b-reference)
- [A different place, only when requested](#a-different-place-only-when-requested)
- [Style reference images](#style-reference-images)
- [Identity anchors](#identity-anchors)
- [Worked example: terrace clip to claymation](#worked-example-terrace-clip-to-claymation)

## Scene Image On (Default)

Follow [visual preparation](visual-reference.md) for the still block first.
Downstream supplied references remain @Image1..N; append selected scene
@ImageN+1, or @Image1 when none exist. Provisional writing leaves the concrete
scene binding PENDING. Source @Video1 keeps identities, place, layout, motion,
camera and timing; the generated full-scene still supplies appearance only.

Add `[Generated Visual Reference Role]` from that guide to either route.
Use the medium on every surface without freezing the still's pose or copying
style-reference people/layout. This scene is not an environment-only plate or
style-only donor; do not apply those roles' people exclusions to the generated
same-cast scene. Approved source/target locks win over incidental still artifacts.
It is never `first_frame`, an editing master, mask or motion reference.

## Scene Image Off (Explicit)

Use the direct templates below without a still prompt, pending scene slot or
Generated Visual Reference Role. Supplied selected images keep their actual
roles and consecutive numbering. A missing supplied reference is not opt-out;
unknown capability remains unresolved rather than silently taking this branch.

## Authority split

| Input | Owns | Supplies none of |
| --- | --- | --- |
| `@Video 1` source master | Subjects and their count, their screen positions, actions, poses, props, the furniture they use, camera path, cuts, timing, source sound, and which place the scene is in | Rendering medium, surface texture, grade |
| Optional environment `@Image N` | How the same place looks in the target medium | People, a different place, changed source geometry, props the shot lacks |
| Style `@Image N` | Medium, palette, line quality, texture, light quality | Subjects, layout, characters, text |
| Identity anchor `@Image N` | One character's design in the target medium | Pose, background, lighting of the sheet |
| Text | The style block, content inventory, guards | Motion already in `@Video 1` |

Describe content only as an inventory that pins who and what must survive.
Retelling every move conflicts with the video.

**The place stays the same.** Restyle the background through an explicit medium
lock. Add an environment image only when selected for the current input,
request or observed failure, with approval; honor no-image requests. It never
overrides source geometry, parallax or timing. Templates below omit absent
roles and number only the actual bindings.

## Route A: full-frame edit

```text
[Edit Goal]
Edit @Video 1. Redraw <people>, <props> and <the source's background surfaces>
in <style name>. Keep every subject, action, prop, layout, camera and timing
from @Video 1.

[Source Video Role]
@Video 1 is the sole editing master. It defines <subject inventory>, <key
props>, <the furniture the subject uses>, <source camera path>, <their> poses and
actions, and event order.

[Environment Reference Role] (omit unless an environment image is selected)
@Image <N> guides the environment's rendering: <the source's place in the target
medium: city, buildings, furniture, plants>. Use it for <street, buildings,
sky, bench, shrub, table surface>. Use no person from it. Do not use its <extra
objects it holds>. Keep geometry and parallax from @Video 1.
The only objects on <surface> are <the source's objects>, one
of each, never a second or duplicated copy.

[Edit Scope]
Redraw <each background element> in <medium>, in the same positions as the
source. <Subject>, <wardrobe
and accessories> and <props> are also rendered in <medium>. Exactly <N> people
appear in the foreground; <background extras>. <Source text surface> shows
<abstract shapes>; no lettering appears anywhere.

[Timeline Inheritance]
Every pose, gesture and contact keeps the timing and screen position of
@Video 1: <beats with times>. <Cadence note for stepped styles.>

[Content to Preserve]
Keep <identity cues>, <props>, <furniture position>, <source camera path> and the
whole performance from @Video 1.

[Style]
<catalog fragment or custom recipe>

[Audio]
Keep the source sound and timing unchanged.
```

Optional blocks, added before `[Edit Scope]`:

```text
[Style Reference Role]          (only with style images)
@Image <N> defines only the visual style: <medium, palette, line, texture,
light quality>. Use none of its subjects, layout or characters.

[Identity Anchors]              (only with anchors)
@Image <N> defines <Name>'s design in <style>: <hair shape, wardrobe colours>.
<Name> is <observable descriptor in @Video 1>.
```

## Route B: reference

Use only when currently supported and justified by the request or reviewed
output. Preserve source duration and ratio. Any trim, padding or retiming needs
current capability evidence and approval for a separate derivative; never
overwrite the original or assume an 8n+1 recipe guarantees returned timing.

```text
Create a new video using @Video 1 as the strict visual and temporal reference.
Follow the output dimensions and duration selected in the generation settings.

[Timeline fidelity: highest priority]
Each output moment corresponds to the same moment in @Video 1 at the same
playback speed, from the first frame to the last. Keep <source camera path>, the
screen positions, and every pose, gesture and contact in the same order and at
the same time as in @Video 1.

[Reference content]
@Video 1 defines content, identity cues, wardrobe, place, geometry, motion,
timing, screen positions and camera. Redraw these in the chosen medium rather
than retaining photographic surfaces.
- 0:00 to 0:NN: <what happens>
- 0:NN to 0:NN: <what happens>

[World]
<The source's place> is rendered in <medium> in the same layout. The only
objects on <surface> are <the source's objects>, one of each. Add the optional
Environment Reference Role only when an image is selected.

[Characters and props]
<The subject> is a <medium> figure with <hair>, <accessories>, <wardrobe>, and a
hand-modelled face. <Props> are <medium>. Exactly <N> people appear in the
foreground; <background extras>. No lettering appears anywhere.

[Style]
<catalog fragment or custom recipe>

[Audio]
Keep the source sound and timing unchanged.
```

## A different place, only when requested

When the user explicitly asks for a different location, add this block. Use it
only on request, never to restyle the background of the same scene:

```text
[Location Change]
The background and the overall location both change. <The source's street,
buildings, plant, bench and sky> of @Video 1 are all removed, and no part of the
original <location> remains. In their place is a different location: <the new
place in the target medium, left to right and near to far>. Every part of the
new location is modelled <medium>.
```

## Style reference images

- One to three images, user-owned or approved generated frames, each with
  SHA-256. One image per frame; no collage or mood board.
- Prefer frames whose content differs from the source, so the model reads them
  as style rather than layout.
  This applies to optional style-only donors, not the default generated
  source-matched full-scene appearance reference.
- For a style image containing people, transfer the requested visual qualities. Bind a separate identity reference only when the brief calls for its subject.
- Never use frames from copyrighted productions or name a studio, artist or
  franchise.
- When the style images and the catalog fragment disagree, the images win;
  shorten the fragment to the medium only.

## Identity anchors

Restyle keeps identity as shapes and colours. For a recurring character that
must look the same across takes:

1. Design the character in the target medium with Seedream and approve it.
2. Select the approved views for the reference roles accepted by the chosen route, per the
   [video-to-video inputs contract](../../../contracts/video-to-video-inputs.md).
3. Bind it after the style images and map it to the source subject by
   observable descriptor.

A single-take restyle without recurring characters needs no anchors.

## Worked example: terrace clip to claymation

Optional: read the [full worked example](restyle-example.md) only when a concrete illustration is needed.

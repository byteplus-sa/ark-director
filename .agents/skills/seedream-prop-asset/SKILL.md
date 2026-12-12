---
name: seedream-prop-asset
description: Plan Seedream prop or product identity sheets, hero objects, vehicles, scene-only wearables and state variants. Check existing references and acquisition first. Exclude standalone product advertising.
---

# Seedream Prop Asset

Write production-grade prompts for BytePlus Seedream prop and product identity
sheets. This skill is for **objects**: held and operated props, hero objects the
camera lingers on, recurring products, vehicles, devices, mechanisms, and
wearables that appear in only some scenes. The output becomes a reusable
`elements/<prop-id>/` reference for Seedance, storyboards, or later Seedream I2I.
Every sheet shows the object from more than one side: **front and back by
default, with a side view added when the object or the user needs it.**

Use this skill when the user wants:
- a prop sheet or prop reference
- a product identity reference for video
- a vehicle, device, tool, or mechanism reference
- a scene-variant wearable (sunglasses, a jacket, a mask) kept off the
  character sheet
- a state variant of an approved prop (open/closed, lit/unlit, intact/broken)
- a continuity mark on a character's body (birthmark, tattoo, scar), see
  Body continuity marks below

Do **not** use this skill for:
- always-worn outfit items, which stay in the character sheet
- locations, set dressing, or furniture that belongs to a place
- commercial product scenes, hero ads, or packshots set in an environment
- exact labels, logos, packaging copy, UI screens, or product lineups
- local edits to an approved prop image
- a full outfit change on an approved character sheet (`seedream-character-outfit`)

Composition hints: `seedream-character-sheet` owns people and always-worn
outfits, `seedream-location-asset` owns places, `seedream-prompt` owns general
product imagery, `seedream-edit` owns point and box edits, and
`html-graphic-render` owns exact copy and layout.

## Source authority

This skill follows the Seedream prompt structure from `seedream-prompt` and
adapts it for prop and product identity references.

- [Seedream 5.0 Pro official blog](https://seed.bytedance.com/en/blog/beyond-generation-it-understands-design-introducing-seedream-5-0-pro)
- [Seedream 4.0-5.0 API Tutorial](https://docs.byteplus.com/en/docs/ModelArk/1824121)
- [Seedream 4.0-4.5 Prompt Guide](https://docs.byteplus.com/en/docs/ModelArk/1829186)
- Workspace [element identification](../../contracts/element-identification.md)
  and [asset naming](../../contracts/asset-naming.md) contracts

When official documentation changes, prefer the live docs over this skill where
they conflict.

## Submission boundary

The caller owns production authorization, request preflight, prompt review,
and submission. This skill returns one of three outcomes without loading sibling
skills: a prompt package, a text-only descriptor when the gate says no sheet is
needed, or a reuse-or-acquire handoff with no prompt when a real asset should
be used instead. A draft or a provider success does not establish approval.

## Gate: does this prop need a sheet?

Identify every visible object, then apply the threshold. A prop needs a
**locked reference** only when at least one row says yes. When the user
explicitly asks for a sheet of an object below the threshold, write it and note
that it is below the threshold:

| Criterion | Example | Locked reference? |
|---|---|---|
| Branded product with a logo or specific design, when the brief authorizes the real brand | canned tuna, fiber modem, phone with app UI | Yes — acquire first |
| The camera lingers on it or it drives the plot | a key, a letter, a device screen the camera shows | Yes |
| It recurs across two or more shots or scenes | the same phone in several ads | Yes |
| Scene-variant wearable | sunglasses worn in some scenes only | Yes |
| Generic, unbranded, briefly visible | a coffee cup, a cake, a tablet in a montage | No — describe in text |
| Held for one or two seconds in one shot | a pen, a glass of water | No — describe in text |

A locked reference is an approved local asset with a content hash, not
automatically a Seedream generation. Choose the source in this order:

1. **Reuse** a project asset whose content hash still matches the identity.
2. **Acquire** an official, authorized, or user-supplied image when the brief
   authorizes a real brand, logo, or labeled product, or the user supplied a
   photo of the object. An unknown or unauthorized brand stays de-identified
   and is described with placeholder descriptors.
3. **Generate** with this skill only when no usable real asset exists, the user
   asks for a stylized or fictional substitute, or acquisition is blocked.

The contract's reuse, hash-check, provenance, and no-copied-approval steps are
in [element identification](../../contracts/element-identification.md).

When the gate says text-only, return a short object descriptor for the scene
prompt instead of a sheet prompt. When in doubt about an unbranded object,
describe it in the video prompt and skip the Element.

**Generic props that invent text.** Some unbranded objects grow lettering in
video whenever they are only named: tubes, jars, jugs, bottles, boxes,
hard-shell cases, garment neck labels, tickets, receipts, and generated screens.
For these, the text-only descriptor states the plain surface positively, for
example "a plain white ceramic jug, smooth solid glaze, nothing printed", and
the caller repeats it word for word in every shot that shows the object. When
such an object recurs across shots and the plain wording still drifts, or the
story needs it, give it a sheet (it already passes the recurrence row). If the
object adds nothing to the shot, leave it out.

**Views and acquisition.** Gather the real front and back, plus the side when the
view plan below calls for it. When the source lacks a planned view, report the
gap to the caller. An unbranded object's missing view may be generated I2I from
the source image; never invent the missing face of a real branded or labeled
product, whose back carries its own copy and marks.

## Default production rule

Plan the views for each prop before writing the prompt.

**View plan.** Default to **front** and **back**. Add **side** when the user asks
for it, or when the object's identity or use lies in its profile. Decide from the
object, and tell the caller the chosen views with one line of why.

Add a side view when the object is deep and its flanks carry detail the front
and back do not show: doors, wheels, handles, hinges, controls, a distinctive
profile silhouette. Front and back are enough when the object is near-symmetric
around its vertical axis, thin or flat, or has plain flanks that repeat the face.

| Object | Views | Why |
|---|---|---|
| Car, taxi, motorcycle, cart, boat, aircraft | front, back, side | every flank carries identity: doors, wheels, profile |
| Machine, appliance, instrument, tool, chair, shoe, bag | front, back, side | profile and controls differ by side |
| Apple, orange, egg, ball, coin | front, back | near-symmetric; the second face shows the other markings |
| Phone, tablet, card, mask, jacket laid flat | front, back | thin or planar; the faces carry it |
| Bottle, can, jar, mug | front, back | rotationally even; the second face turns the object |

When the object is ambiguous, ask whether the shots will show its flanks; if they
will, add side. Top, underside, and edge views are single-view requests, never
part of the default plan.

**Angle per view.** A flat or planar face, and a rotationally even object (fruit,
bottles, cans), is shown straight-on at eye level. A volumetric object whose
flanks differ is shown at a three-quarter angle from slightly above eye level so
the near flank reads with the face. **Side** is always a full profile, square to
the object.

**Flanks.** Image models mix up left and right and ignore "the opposite side".
For a three-quarter view of an object whose flanks differ, and for any
three-view sheet, load [view layouts](references/view-layouts.md) before writing
Composition: it holds the turntable flank rule, the frame-term table, and the
three-view and long-object Composition blocks.

**Layout.** One sheet, one image, with the views placed directly on one
continuous seamless background and separated by empty space only. No boxes,
frames, borders, divider lines, or off-white rectangles behind a view. Say
"view" in the prompt, never "panel", which invites boxed frames.

- two views: front left, back right, in one row
- three views: front, side, back from left to right in one row, in turnaround
  order
- long, low objects (vehicles, long tools): a single row makes each view tiny,
  so put front and back in a top row and the side profile centered beneath them,
  on a square canvas

Every view is drawn at the same scale, the object the same height in each, with
a clear margin of at least 6% of the sheet requested to the canvas edge and the
next view. Width targets cannot all fit a row (widths plus margins can pass 100%),
so ask for equal height. Check scale by height or wheel diameter, never
width: a profile is wider in frame than a three-quarter view at equal scale.

A single `front`, `back`, `side`, `top`, `edge`, or `detail` image is still valid
when a shot needs one specific angle or the user asks for one view only. A
close-up of an identity-critical detail the views cannot resolve is its own
`detail` image, never a fourth view. An existing `hero` three-quarter image stays
a valid reference; do not rename or replace it.

**State variants.** A state variant shows only the views where the state is
visible. Default to front, add back or side where the state change shows, and
reuse the identity descriptor word for word.

**Background.** Pure white seamless, one continuous field across the whole
sheet, with only a faint contact shadow directly beneath each object, so the backdrop does not leak into generated video. Switch
to neutral light gray when the object is white, silver, or chrome, or such parts
make up a large share of its silhouette, or it is clear or translucent and its
silhouette would be lost on white — check the candidate
before choosing — or when the project's approved props or character sheets
already use gray. Gray keeps the same faint contact shadow. Never use a
colored, gradient, textured, or scene background. A transparent delivery asset
is a separate output; never key the white reference into transparency.

**Lighting.** Neutral, even studio light with neutral white balance, identical
across views. Controlled shape-revealing highlights on metal, glass, and gloss
are allowed, as is a gentle raking light to read embossing, engraving, or
texture. No scene mood or color cast.

**One canonical state.** Each image shows one state, stated explicitly: closed
or open, folded or extended, screen off or a specified screen, unlit or
glowing. Default to the state seen most on camera. Every other state needed on
camera gets its own image in the same element folder, reusing the identity
descriptor word for word.

## Flexible prompt structure

Use this order for the sections that apply. Do not add empty boilerplate:

- **References** only when images are provided
- **Task** when the mode needs clarification
- **Subject** for every prop image
- **Setting** for every prop image, because it fixes the background
- **Style** and **Lighting** when they add relevant direction
- **Composition** for every prop image
- **Text in image** only when non-exact model text is expressly accepted
- **Constraints** only for useful quality, continuity, and exclusion requirements

**When drafting or revising a sheet**, use the applicable [field instructions](references/sheet-fields.md)
for ordered references, identity, materials, state changes, view layout and
text constraints. Stop after the gate for a descriptor or acquisition handoff.
For an isolated revision, preserve approved fields and check only the change
and its dependencies.

## Standard prompt template

Use two views by default. For a third or single view, use the matching
[composition instructions](references/sheet-fields.md#7-composition).
Include a Side description only when showing that view.

```text
Task:
Text-to-Image (T2I)

Subject:
Prop reference of one [object]: [silhouette and proportions], about [real-world size], [materials and finish], [colors], [2-4 identity-critical details], [canonical state]. One [object] only, the same object in both views, identical design. Front: [front-face details; "smooth solid surface, nothing printed" where unprinted]. Back: [back-face details].

Setting:
Isolated on a pure white seamless background that runs continuously across the whole sheet as a flat even field with no floor line, with a faint contact shadow directly beneath each object that does not join the next. No other objects.

Style:
Photorealistic product-reference photography, 50mm lens, true material micro-texture, not CGI-waxy.

Lighting:
Soft, even, neutral studio light, gentle fill, neutral white balance, controlled highlights on [material], identical across both views.

Composition:
Two views side by side in one horizontal row on one continuous background, separated by empty space only: left, the whole object in a [front three-quarter / straight-on front] view; right, the same object turned half a revolution on a turntable, in a [rear three-quarter / straight-on back] view. Both views drawn at the same scale, the object the same height in each view, each centered with a clear margin of at least 6% of the sheet on every side; same framing and lighting, deep focus across the object.

Constraints:
Quality: sharp material detail, clean silhouette, consistent design across both views
Negative: no hands, no people, no other objects, no readable text, no logos, no colored or gradient background, no boxes, frames, borders, or divider lines, no off-white rectangles behind the views, no cropped edges, no extra views, no labels or captions, no watermarks
```

## Worked examples

Load [worked examples](references/worked-examples.md) when writing a first prompt
of a kind or checking a layout: a photoreal front and back sheet (an apple) and a
stylized three-view vehicle sheet with the stacked long-object layout. Both are
hypothetical patterns without bundled result evidence.

## Body continuity marks

A birthmark, tattoo, or scar that must stay consistent across shots is a
close-up reference, not a prop sheet. Load
[body continuity marks](references/body-continuity-marks.md).

## QA after generation

Inspect every candidate before selection and return defects to the caller.
Load [prop QA](references/prop-qa.md) for the checklist: planned views and
flanks, one scale, margins, one continuous background, count, invented text,
state, and fictional markings.

## Downstream binding

When a Seedance or storyboard prompt binds the approved prop:

- reference only the selected image whose state the shot needs
- a multi-view sheet binds as one identity reference; name the face the shot
  shows ("the back of the [prop]") so the model reads the matching view
- when a shot needs one face alone, generate that single-view image I2I from the
  approved sheet rather than cropping the sheet
- copy the approved descriptor word for word
- for blockout or reference-to-video use, add "Use only the [prop] from
  @Image N — not its background."

## Suggested file targets in this workspace

Save generated images under `projects/<project>/elements/<prop-id>/` beside the
element manifest:

- `prop_<prop-id>_sheet_v<NN>.png` for the front and back sheet, with or without
  the side view
- `prop_<prop-id>_<view>_v<NN>.png` for a single `front`, `back`, `side`, `top`,
  `edge`, or `detail` image
- `prop_<prop-id>_<state>-<view>_v<NN>.png` for a state variant, for example
  `prop_<prop-id>_open-front_v<NN>.png`
- `prompt_prop_<prop-id>_<view>_v<NN>.md` as the exact prompt snapshot beside
  each output, using `sheet` as the view for a multi-view sheet

Record the approved filename as `selected_variant` in the project's element
manifest (`prop.md` or `element.md`, whichever the project already uses), and
note the planned views and the one-line reason beside it. An existing
`prop_<prop-id>_hero_v<NN>.png` keeps its name.
Acquired brand or product files record `generation: none` and have no
`prompt_prop_` snapshot.

## Quick defaults

Preserve the selected model before considering defaults. If none is selected,
resolve the configured exact model ID and verify the requested operation,
reference count, size, format, and parameters against the current provider and
destination tool schema. Unknown capability evidence remains unresolved.
Do not substitute a model, transport, full-frame operation, or extra calls
without authorization. Offer alternatives as unselected proposals.
In prompt-only mode return the prompt, ordered references, and separate verified
or unresolved settings; do not submit. Reconcile an interrupted or ambiguous
submission before any retry or transport change.

- Model: preserve the selected model; otherwise use the verified workspace binding.
- Format: request `png` only when supported by the selected operation and tool.
- Prompt optimization: `standard` only when the selected tool exposes it.
- Typical size:
  - `2816x1584` for front and back sheets and for three-view single-row sheets
  - `2048x2048` for the stacked long-object sheet and for single views
- Watermark: false where the tool supports it

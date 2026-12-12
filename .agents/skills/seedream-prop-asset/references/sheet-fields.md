# Writing a prop identity sheet

## 1. References (when provided)

List every reference image the user provides, in order:

```text
References:
@Image 1: approved prop sheet or authorized product photo — shape, proportions, materials
@Image 2: style reference — project render style
@Image 3: material or finish reference
```

Rules:
- Omit the References section when no images are provided.
- An approved prop image or authorized product photo is the highest-priority
  identity reference and goes first.
- Bind every reference again where it controls the output: "Use the shape,
  proportions, and paint layout from @Image 1, the render style from @Image 2,
  and the brushed-steel finish from @Image 3." A reference inventory alone is
  not sufficient.
- For a continuity mark on a character's body, see [body continuity marks](body-continuity-marks.md).

## 2. Task type

Use **Text-to-Image (T2I)** only when the prompt uses no reference images.

Use **Image-to-Image (I2I)** whenever any reference guides shape, material,
style, state, or another visible property. This includes first-pass sheets built
from photos or concept art, and every state variant of an approved prop.

## 3. Subject

```text
Subject:
[Prop reference of one <object>: silhouette and proportions, real-world size, materials and finish, colors, identity-critical details, wear, canonical state, count. Then each planned face: Front: ... Back: ... Side: ...]
```

Always include:
- **the object and its count** — "one coin only"; for a matched set, the exact
  number and that every item shares one design
- **silhouette and proportions** first, then materials and color
- **real-world size in words** — dimensions or a familiar comparison ("about one
  metre long", "palm-sized", "the size of a thumbnail"); never hands, rulers, or
  other objects in frame for scale
- **the few identity-critical details** the video must reproduce (a knurled grip
  band, a chrome hood ornament, rows of brass pegs); a complex object may need
  more, but each one earns its place. Count repeated features per face ("a front
  door and a separate rear door, each with its own brass handle")
- **wear, age and any recorded `emotional_function`** only as the story needs,
  as visible fit, scale or age ("the slot just fits one hand"), never mood words
  or invented damage; and **the canonical state**, stated explicitly
- **each planned face described on its own** — "Front: ... Back: ... Side: ...".
  The back is not a mirror of the front: name its identity-critical details
  (rear lights, a stitched seam, an unmarked case back, the stem end) so the
  approved sheet fixes them as canon instead of letting each regeneration
  invent a different one. When the flanks differ, name each flank's features
- **faces told apart by pattern, color, or placement** — blush, crown lean, which
  side a handle sits on — never by damage. Do not pair "unblemished" with a dark
  mark on the same face: a dark mark with no "natural pattern, no scar or spot"
  reads as a blemish
- "the same object in all views, identical design"

Copy the approved descriptor word for word into every later variant and every
prompt that binds the prop.

**Held props** appear without hands, with the grip area and any operated
controls visible.

**Wearables** appear unworn — no person, head, mannequin, or body part — in the
configuration seen on camera: glasses with temples open, a jacket laid flat.

**Surface print.** Unless exact text is required, describe every surface that
could carry print as plain: "smooth solid surface, nothing printed" on each
face, or an angle that hides the printed area. Fine texture standing in for
print tends to render as pseudo-letters. Add "no readable text, letters, or
numbers" after the positive wording and check the candidate for marks that
read as writing. A sheet with invented lettering teaches the video to animate
it.

## 4. Setting

```text
Setting:
Isolated on a pure white seamless background that runs continuously across the whole sheet as a flat even field with no floor line, with a faint contact shadow directly beneath each object that does not join the next. No other objects.
```

Gray variant: replace "pure white" with "neutral light-gray seamless studio";
keep the rest of the line.

## 5. Style

Match the project's approved render style so the prop sits in the same world as
its characters and locations. Pick 2–4 anchors:

- photorealistic product-reference photography, macro or 50mm lens, true
  material micro-texture
- stylized 3D animated-feature prop design, sculpted appealing forms, authored
  materials, not photoreal
- period-authentic production-design reference

For photoreal props, ask for honest material response and real micro-texture
rather than a waxy CGI finish.

## 6. Lighting

```text
Lighting:
Soft, even, neutral studio light, gentle fill, neutral white balance, controlled highlights on [metal/glass], identical across all views.
```

No mood lighting, colored gels, hotspots, or blown highlights. Emissive parts
(screens, LEDs, lamps, magical glow) stay off unless the glowing state is the
canonical one.

## 7. Composition

Two views (default): use the Composition block in the [standard prompt template](../SKILL.md#standard-prompt-template).

Single view, only when one angle is requested:

```text
Composition:
Single isolated [front / back / side] view on a continuous background, the whole object centered with a clear margin of at least 6% of the sheet on every side, deep focus across the object.
```

Core rules:
- the whole object fits inside every view — no cropped ends, wheels, handles, or
  straps — with a clear margin to the canvas edge and to the next view
- one object per view, unless the prop is a matched set or the user asks for a
  multi-prop board
- one scale for every view (the object the same height), and each object large enough to
  read its identity details at thumbnail size
- one continuous background: no boxes, frames, borders, divider lines, off-white
  rectangles, labels, or captions; views are identified by the plan, not by text
  or shapes in the image
- three views at most; a third view or a long object uses [view layouts](view-layouts.md); a detail close-up is a separate image

## 8. Text in image

Omit by default. When readable copy carries identity (labels, wordmarks, plates,
packaging), use the first route that applies:

1. Acquire the real authorized asset.
2. Generate a text-free base here, then finish the copy deterministically.
   This suits flat, near-frontal surfaces with a blank label area; curved
   packaging or oblique views need the real asset.
3. Only when the user has said model-rendered text is acceptable, quote it in
   double quotes with its surface, size, and color. A conditional or
   hypothetical mention does not count: leave the surface blank and tell the
   caller the option exists.

A fictional identifier the user accepts as model text (a taxi roof number, a
plate) is quoted once and must read identically on every view that shows it.

Never invent a real brand's logo. A device screen the camera shows is a
`screen_` reference: exact UI goes to `html-graphic-render`, invented screen
imagery to `seedream-prompt`.

## 9. Constraints

Use the Negative line of the standard prompt template and add only what the
object needs: no mannequins or body parts for wearables, no reflections of
other objects for chrome or glass, no glow, beam, or effect unless canonical.
Set resolution with `size`, not a quality word.

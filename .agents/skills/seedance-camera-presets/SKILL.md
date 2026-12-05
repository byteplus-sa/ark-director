---
name: seedance-camera-presets
description: >
  Turn a named camera move or preset — dolly, pan, tilt, orbit, crane, jib,
  tracking, handheld, FPV, aerial, bullet time, dolly zoom, crash zoom, whip
  pan, optical zoom, Dutch angle, one-take, or static — or a shot framing
  (single, two-shot, over-the-shoulder, over-the-hip, point of view, insert) —
  into a canonical, drop-in Camera block for the Seedance 2.5 six-part prompt
  formula.
  Use when the user asks for a camera
  preset, camera movement style, shot framing, or a shot's camera treatment,
  and when a shot plan names a move or framing to word.
  Bullet time here is the camera-orbit technique (freeze + orbit); speed-ramp
  and slow-mo timing belong to seedance-pacing-presets. One-take here is the
  pass-through camera path; single-shot no-cuts pacing belongs to
  seedance-pacing-presets. Lens and focal-length optics belong to
  seedance-lens-presets.
---

# Seedance Camera Presets

The caller may compose generic camera intent with `seedance-prompt`, preserving
the selected model, coherent simultaneous moves and ordered phases. The caller
owns verified adapter syntax and model/operation review applicability before
genre or language. Historical 2.5 examples below do not authorize parameters,
post work or probes on another model.

This skill turns a named camera preset, movement style, or camera personality into a
canonical, drop-in **Camera block** for the Seedance 2.5 six-part prompt formula
(Subject + Action + Scene + Visual Style + Camera + Audio). It is a
**prompt-composition-only** skill: it never calls MCP tools or the Ark API, and
it never runs generation. The base prompt grammar — the six-part formula,
`@Image N` / `@Video N` reference-role syntax, `At Ns` timestamp syntax, and
audio bracket syntax — is defined in `seedance-prompt` and is **not
redefined here**. Verify any special syntax for the selected exact model;
compose with `seedance-prompt` for generic creative text and the full prompt
contract; this skill only adds the preset bank on top.

The output of this skill is always a **Camera block** — one or two sentences
describing shot size, angle, camera movement, and speed — plus any timestamped
transition phrasing, ready to be inserted as the `Use <camera block>.` line of
a Seedance 2.5 prompt.

## Source authority

The preset bank is built from the official Seedance 2.5 camera vocabulary. All
sources accessed 2026-08-13:

- [BytePlus ModelArk prompt guide](https://docs.byteplus.com/en/docs/ModelArk/2607689) — official prompt guidance
- [Seedance 2.5 launch blog](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5) — official announcement

**The base grammar is defined in `seedance-prompt`.** This skill adds the
preset bank and Camera-block composition rules; it does not restate or replace
the six-part formula, reference-role syntax, or audio syntax from that skill.

The framing templates are the exception to the official-vocabulary basis: they
use common film language, are marked as heuristics where they appear, and are
not verified model controls.

## Preset catalog (on demand)

The full catalog — basic moves, named techniques, camera styles, shot size,
angle, viewpoint, and framing templates, plus the move-and-framing composition —
lives in [preset-catalog.md](references/preset-catalog.md). Read it when naming
a preset, choosing a style, or filling the shot-size, angle, or framing knobs.
This entrypoint keeps the choice rules, parameter schema, output grammar,
locked-off and named-move behavior, guardrails, and self-check.

## Brief-led choices

Choose speed from the action, audience effect and readable reveal, not the
move name or genre. Preserve explicit slow, quiet, static and source-motion
locks. With delegated camera direction, propose a custom path without requiring
the user to name its technical components. These are authoring choices, not
new provider parameters or guarantees of execution.

Camera styles are optional ingredients, not a purity rule. Use one treatment,
a compatible compound treatment, a custom path, or ordered style transitions
according to intent. Within the same interval, directions must be compatible:
orbiting while rising and tilting down can work together; a physically fixed
tripod and a physical orbit cannot. Return conflicting locks for clarification.
Across intervals, mark the handoff: controlled observation can become frantic
handheld at a story event without imposing that change on every clip. Preserve
an explicit single-style request, including its slow or quiet qualities.
Each shot in a clip that cuts retains its own move, size and angle.

## Parameter schema

Fill these knobs when composing a Camera block. Only `move` (or `style`) is
required; everything else is optional.

| Parameter | Meaning | Rules |
|---|---|---|
| `move` | Named preset or custom camera path | Name the move, compatible compound components or ordered phases; with `style`, `move` may be "auto" or omitted. |
| `style` | Named or custom camera treatment | Optional; one treatment, compatible combination or ordered transitions with clear interval boundaries. Preserve explicit style locks. |
| `subject` | What the camera follows, plus where the move starts and ends | State a named subject whenever one exists (`@gloria`, `Gloria`, `the courier`). For technique presets, state which subject the camera follows and where the movement begins and ends. |
| `shot_size` | From the shot-size vocabulary | Optional; e.g. `medium close-up`. |
| `angle` | From the angle vocabulary | Optional; e.g. `low angle`. |
| `framing` | From the framing templates | Optional; one per shot. Name each featured subject and its screen side. |
| `timestamp` | Optional `At Ns` moment for a transition or beat | Use only for critical handoffs or transitions. A time budget, not frame-accurate. |
| `stack` | Number of simultaneous moves in one shot | Default to one move, with one compatible secondary when useful (e.g. `dolly in` + `tilt up`). This two-move heuristic is not a provider limit: preserve explicitly requested coherent choreography with clear paths, timing and start/end states. A clip that cuts has one Camera block per shot. |
| `speed` | Pace of the move | Derive from intent and preserve requested pace; use words such as `slow`, `fast`, `rapid`, `leisurely` rather than numeric fps. No universal slow or fast default. |

## Output grammar

The Camera block drops into the Camera slot of the six-part formula, replacing
the `<camera treatment>` placeholder:

```
<Subject> performs <action> in <scene>.
The visuals feature <visual style>.
Use <camera block>.
Audio includes <audio>.
```

**Camera-block template:**

```
Use [At <N>s, ] <camera path with compatible components and ordered phases>, <shot size>, <angle>, <speed> [; <timestamped transition>].
```

**Worked example (T2V, dolly-in preset):**

```
@Image 1 defines Gloria's appearance, hairstyle, and clothing. Do not use the background of the image.
Gloria walks through the neon alley at night, rain-slick asphalt reflecting the signs overhead.
The visuals feature a magenta neon sign frame-right as the key on Gloria's face, cold blue spill from the alley mouth behind her, and rain streaking through the light in the foreground.
Use a slow dolly in toward Gloria's face, from a medium shot to a medium close-up, low angle, ending on a static lock as she stops and turns toward the camera.
Audio includes rain pattering and a distant car engine.
```

The `Use ...` sentence is the Camera block. It references the named subject,
gives the shot size and angle, states one primary move with its start and end,
and matches the style of a full Seedance 2.5 prompt. The light is a named,
motivated source rather than a grade; a grade, when one is wanted, belongs to
the color-grade skill or to post.

## Moves that read

A clear camera statement describes the intended viewpoint and change. Missing
direction is a possible repair hypothesis, not proof of why a take feels flat.
Choose a move or hold from the brief; verify execution in actual playback.

- State a move for every moving shot, with an active verb and a speed: the
  camera drives in fast, sweeps left, rises over, snaps to, glides behind.
  Gentle movement and sustained stillness are valid when they serve intent;
  no mandatory acceleration, aggressive move or closing hold is implied.
- Give a timed beat to the move only where it matters (`At 3s, crash-zoom in on
  <subject>`); otherwise the start and end states carry it.
- In a clip that cuts, each shot carries its own Camera block. The shot plan
  (the shot-design skill) decides which shots move; this skill words them.

## Edge cases and guardrails

- **Optical zoom is not a dolly zoom.** A dolly zoom requires physical camera
  movement plus counter-zoom. If the user wants true optical zoom, write
  `purely optical zoom on a locked-off tripod`; if they want the dolly-zoom
  effect, write `the camera physically dollies in while the lens zooms out`.
- **Timestamps are a time budget.** `At Ns` allocates time to a beat; it is not
  a frame-accurate edit point, and actions may land slightly before or after
  the boundary.
- **Coherent moves per shot.** Default to one or two compatible moves as a
  planning heuristic. Preserve explicitly requested coherent choreography;
  check paths, timing and readability rather than rejecting by count alone.
  Within the same interval, return conflicting simultaneous directions for
  clarification instead of silently deleting a requested move. In a clip that
  cuts, write one Camera block per shot.
- **A locked-off shot is a recorded choice.** State the static camera in the
  Camera block and record its `static_reason` in the shot plan (the
  shot-design skill owns the allowed values). The Seedance 2.5 MCP tool exposes no `camera_fixed`
  field (checked 2026-10-06; `seedance-prompt`'s legacy parameter snapshot documents it
  for the 2.0 REST API), so the prompt carries the lock. A hold may stand alone
  or follow motion according to the intended beat.
- **One-take needs explicit order.** A one-take shot must list the subjects,
  spaces, and events the camera passes through **in order**; an unordered list
  lets the model cut or reorder the passage.
- **Framing preserves blocking.** Preserve approved blocking; neither a height
  difference nor a power imbalance is required for an over-the-hip shot.
  Look/reaction shots are optional, not extra coverage to add automatically;
  clarify the viewpoint when it is unclear.
- **Inherit, don't restate.** If a `@Video` reference already defines motion or
  camera movement, state **only which attributes to inherit** and let the
  preset apply to anything the reference does not cover. Repeating the motion
  can conflict with the reference itself.
- **Generation parameters stay in the API.** Duration, resolution, aspect
  ratio, and watermark never go in the prompt, including a sentence such as
  "composed for 2.39:1"; set the ratio as a parameter.
- **Numeric optics are advisory.** Focal length, aperture, and shutter values
  may be included, but always pair them with the intended **visible result**
  (e.g. `shallow depth of field — background soft with compressed bokeh`), per
  the official guide.
- **Rack focus routes to the lens skill.** A focus change is not a camera move;
  the lens preset skill owns rack focus wording and scoped historical evidence.
  Preserve requested focus planes and endpoints; post defocus is an unselected
  alternative requiring authorization.

## Self-check checklist

Before a Camera block is submitted as part of a Seedance 2.5 prompt, verify:

1. The move is a named preset or a clear custom path, with compatible compound
   components or ordered phases as needed. Describe uncommon terms through
   their visible change; preset membership is not an acceptance gate.
2. Moves are compatible and readable, including explicitly requested coherent
   choreography beyond the two-move heuristic; unresolved conflicts are returned.
3. The Camera block names the subject the camera follows whenever a subject
   exists, and states where the move starts and ends with an active verb and a
   speed.
4. No numeric aperture or focal value appears alone without a visible result.
5. Shot size and angle come from the listed vocabulary when specified; common
   cinematography additions are not presented as official model controls.
   A framing template names each featured subject and its frame side and
   keeps a foreground subject soft and unfeatured.
6. Any timestamp uses `At Ns` syntax and is reserved for a critical beat or
   transition — not paced frame-by-frame.
7. A continuous whip pan gives its trigger, direction and landing within the
   same take. For a cut transition, describe the cut and the outgoing and
   incoming motion. Include an occluder when the transition uses one.
8. A one-take shot lists subjects, spaces, and events in order.
9. Generation parameters (duration, resolution, aspect ratio) are absent from
   the prompt text.

A Camera block that passes all nine checks is ready to be composed into the
full creative prompt by `seedance-prompt`; exact-model syntax is verified by the caller.

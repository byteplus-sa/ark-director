# VFX edit

Mode reference for [Seed Genjutsu](../SKILL.md). The entrypoint's selected
scope and current workspace contracts take precedence over these recipes.
Internal mode links load guidance; they do not invoke another skill.

**Prompt-only:** return a provisional prompt with proposed references and
unresolved source facts or execution settings. Do not invent inspection or
approval. This scope needs no uploads, production locks, dependent asset
generation or production-state writes; QA and submission steps apply only
to separately authorized production.

Write production-grade prompts for BytePlus Seedance **video-to-video VFX
editing**, defaulting to the Seedance 2.5 structured edit-goal grammar. This
skill is for editing **existing footage** — not text-to-video generation. The
source clip is the anchor; the prompt describes what to change.

Use this mode when the user wants to:
- **replace a background or location** in an existing video clip
- **add or modify an element** in-frame (creature, object, effect)
- **rebuild the entire environment** around a moving-camera shot
- apply any **footage-driven visual effect** with Seedance
- chain VFX shots where the last frame of one becomes the first frame of the next

Do **not** use this mode for:
- text-to-video generation from a blank prompt (use `seedance-prompt`)
- image-to-video from a still frame (use `seedance-prompt`)
- character sheet or location still generation (use Seedream skills)
- rebuilding the whole cast, wardrobe and world while keeping only the source
  motion, camera and timing — that is a motion-recast task
  ([Motion recast](motion-recast.md)), not this mode
- replacing one character, outfit, product, prop or object while keeping the
  rest of the shot (use [Object swap](object-swap.md))
- redrawing the whole clip in a new visual medium with the same content (use
  [Restyle](restyle.md))

> **Version note**: Seedance 2.5 editing is the default; see
> [Seedance 2.5 editing](seedance-25-edit.md#seedance-25-editing).
> The legacy methodology (sections 1–11 in the references) targets Seedance 2.0
> and applies only when that path is explicitly selected. `seedance-prompt`
> remains the general prompt authority for any selected exact model, with
> capability and execution decisions owned by the caller.

> **Resolution:** Confirm exact model, operation and transport in [routing.md](../../../contracts/routing.md). Ordinary generation and native Draft promotion have distinct limits. Preserve the selected model.

This mode is designed to partner with:
- [Execution](execution.md) for the end-to-end submission, poll, and save pipeline
- `seedance-prompt` for general text-to-video, R2V, editing and extension prompts
- `seedream-*` skills for generating reference images used in VFX prompts


## Input and output contract

Input: an inspected source clip, model and edit operation, and may_change/must_preserve contract.

Output: a mode-appropriate VFX prompt with ordered source/Element bindings.

## Procedure and reference loading

Use seedance-25-edit for the default 2.5 branch. Legacy source/change, integration, and compact references apply only to an explicitly selected supported 2.0 path; the legacy 4K examples never set 2.5 parameters.

Legacy examples do not authorize new plates, references, sound changes or
shortened performances. Preserve the full fractional source timeline,
independent sound spans and offsets. Native audio may stay unchanged; replace
example SFX-only clauses with the selected audio scope. Any trim, retime or
other approved derivative needs its specific approval, span, separate hashes
and timing/audio consequences. Unknown feasibility blocks execution, not
provisional writing.

Read only the mode-specific resources needed for the request. Reference paths
mentioned in prose are relative to this reference directory unless a link says otherwise.

- [Legacy Source And Change](legacy-source-and-change.md) — 1. Asset preparation (always first); 2. Subject definitions; 3. Prompt and task type; 4. Locks; 5. Change; 6. New world.
- [Integration And Timing](integration-and-timing.md) — 7. Lighting (embedded); 8. Space (layered); 9. Timing (if applicable); 10. Audio (diegetic only); 11. Quality and constraints.
- [Legacy Vfx Levels](legacy-vfx-levels.md) — The three VFX levels.
- [Fidelity And Continuity](fidelity-and-continuity.md) — Resolution: model and operation first; Photoreal creature / element integration; Duration discipline; Integrating with project elements; Chaining VFX shots.
- [Compact Legacy](compact-legacy.md) — Alternative: compact format; Structure patterns (quick reference); Seedance 2.0 input limits (reference).
- [Seedance 25 Edit](seedance-25-edit.md) — Seedance 2.5 editing.

## Submission boundary

This mode returns a prompt package. The caller owns authorization, prompt
review, submission and approval under the workspace production policy; missing
inputs stay unresolved rather than invented.

## Inputs the provider rejects or misreads

Check these before writing, because no wording fixes them:

- Preserve the source soundtrack. Preparing a separate muted input needs an explicit audio decision and verified destination requirements.
- **Storyboards and boards.** Never bind a storyboard grid, board panel or
  sketch as `@Image N`: panel numbers and the sketch or watercolour look leak
  into the video and output-copyright rejections rise. Boards plan the shot;
  the staging goes into prompt text and only character, location, prop and
  texture element references are bound.
- **Negated shapes.** "Never a cone" does not remove a strong visual prior;
  describe the wanted shape positively ("a hazy twin-humped cloud rising from
  the saddle between the peaks"). A night world states its black sky, low
  exposure and a small pale moon explicitly.

## Source authority

The VFX methodology in this mode is sourced from:
- [Dreamina Seedance 2.0 prompt guide](https://docs.byteplus.com/en/docs/ModelArk/2222480)
- [Seedance video generation API](https://docs.byteplus.com/en/docs/ModelArk/1520757)
- Project conventions for asset structure and `@tag` references (characters, locations, props live under `elements/<element-id>/` and are referenced by `@tag` in prompts)

When the official guide is updated, prefer the live page over this mode where
they conflict.

## Core principle: the source clip is the lock

In VFX editing, the source video is the **identity anchor**. The prompt must
preserve what the model should keep (subject identity, performance, camera
motion) and describe only what should change. Never write a VFX prompt that
re-describes the entire scene from scratch — that tells the model to ignore the
source footage.

The `@Video N` source-clip binding plus the `Locks:` heading enforce this
discipline. Legacy VFX recipes use short natural-language headings followed by
a colon. The general `seedance-prompt` skill treats headings as optional
structure, not provider syntax.

A VFX prompt is only as good as the source footage. **Shoot each clip already
knowing the effect you want** — stable, well-lit, single-subject footage with a
clear, describable camera motion locks more reliably than improvised footage.
That one habit makes every downstream prompt easier to write and more likely to
hold.

## Recommended prompt structure — VFX Edit

Legacy Seedance 2.0 VFX prompts use short natural-language headings with a colon.
This is a local legacy recipe, not a requirement of the general prompt skill.
Assemble in this order. Omit a heading only when it does
not apply to the task.

```text
Asset preparation:
@Video 1: source clip — [subject, action, camera motion, duration]
@Image 1: [element reference] — [role: character/location/prop sheet]
@Image 2: [texture reference] — [role: texture only, ignore background/lighting]

Subject definitions:
Define the [2-3 core static features] in @Video 1 as [Subject_Label]

Prompt:
Task type: Video Editing
Strictly edit @Video 1, and modify [what changes] at [timestamp]. Preserve [locks].

[New world — full description of the replacement or added environment/element]

Lighting: [lighting that lives inside the world, never a pasted-on layer]

Space: [foreground, midground, background depth]

Timing: [when the change triggers, how it progresses — if applicable]

Audio: [diegetic sound that physically exists in the new world]

Quality and constraints:
Quality: photoreal, 4K, [look/grade]
Constraints: [NON-IP, face protection, no-warp, camera-motion lock, etc.]
```

## Iteration discipline

Users often iterate in small steps: "softer light," "from the right,"
"bigger mountains," "make the creature larger," "a beat before the zoom,"
"keep the original runtime." Change **only the named thing** and keep the rest
of the prompt stable — re-rolling the whole prompt loses what already worked.

When refining a generated still or frame, edit the chosen result (pass it back
as the base) and fix only what is off, rather than starting over.

## Voice

Write in a terse, kinetic, physically precise director's voice within each
heading section. Name exact materials, behaviors, scale, lenses, angles, and
moves. Avoid generic adjectives — no "beautiful," "stunning," "amazing,"
"cinematic" — use texture words instead. Don't inflate, don't soften, don't
explain what things "represent."

An edit inherits the source camera, so the camera discipline below applies to
the parts a VFX prompt adds or regenerates: a new BEFORE plate, an inserted
shot, a chained continuation or a re-staged retake. Give each such shot one
action with its intent, a size, a lens intent, a stated camera move and a named,
motivated light source; a single setup with no camera statement reads flat.
About 0.8 s per shot is a provisional caution, not a provider limit or guaranteed
merge threshold. Preserve requested timing; offer assembly for precision or
demonstrated failure and return conflicts with source locks or workflows.

## VFX prompt checklist

For a supported legacy 2.0 VFX prompt, verify the items below. For 2.5 editing,
use the checklist in [the 2.5 edit reference](seedance-25-edit.md);
do not impose legacy headings or 4K parameters on that branch.

- [ ] **`Asset preparation:` is first** — `@Video 1` is the source clip, with
      subject, action, camera motion, and duration in the role description
- [ ] **Source inspected** — duration, fps, aspect probed; `@Video 1` role built
      from footage, not from a one-line summary
- [ ] **`Subject definitions:`** — subjects defined with `Define ... in @Video 1
      as <Label>`, 2-3 static features each
- [ ] **`Prompt: Task type: Video Editing`** — `Strictly edit @Video 1` declared
- [ ] **`Locks:`** — identity, performance, and camera motion are locked, using
      `<Label>@Video 1` binding
- [ ] **Change named with timestamp** — `At 0:NN` for localized changes
- [ ] **`New world:`** — the replacement/added element is fully described
- [ ] **`Lighting:`** — light sources are physical, not pasted
- [ ] **Lighting fork decided** — preserve-subject vs relight-all chosen
      explicitly
- [ ] **Integration recipe applied** — light direction, environmental bounce,
      optics/atmosphere, edges/grounding (if subject composited into new world)
- [ ] **`Space:`** — foreground, midground, background depth
- [ ] **`Timing:`** — sequential changes have timestamps (if applicable)
- [ ] **Timed moves dual-anchored** — semantic + numeric cues (if camera move
      synced to dialogue)
- [ ] **Lip-sync window checked** — quoted line fits the surviving dialogue
      window (if lip-sync is the payoff)
- [ ] **`Audio:`** — every sound has a physical source; `SFX [and source
      dialogue] only` declared
- [ ] **`Quality and constraints:`** — visible face detail,
      source locks, and quality criteria included
- [ ] **Supported resolution** — validated for the selected model and operation;
      faces require output QA rather than an automatic switch to 4K
- [ ] **`@tag` references** — project elements referenced by tag and bound to
      `@Image N`, not re-described; no storyboard or board image is bound
- [ ] **Positive shapes** — wanted shapes and night states described positively,
      not by negation
- [ ] **Creature realism demanded** — wildlife-doc realism, species behavior,
      scale explicit (if creature added)
- [ ] **Texture `@Image N` reference** — second input added if CG still reads
      fake (if creature added)
- [ ] **Living micro-movements** — added for static creature holds
- [ ] **Prepended-intro budget computed** — `total − intro = surviving window`
      (if intro prepended)
- [ ] **Iteration discipline** — only the named change applied, rest of prompt
      stable (if iterating)

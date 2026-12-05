---
name: seedance-character-sheet
description: Write Seedance video character-sheet prompts. Use for 360 turnarounds, animated identity references or performance cards. Not for static sheets, generation or asset registration.
---

# Seedance Character Sheet

Turn a supplied character design into a reusable video-reference prompt.
Keep persistent identity separate from temporary state, demonstrated performance
and the next scene's direction. A video sheet supplements approved design;
it is not a replacement for scene acting or a guarantee of consistency.

## Boundary

This is a prompt-only leaf. Work from supplied text, references and caller
inspection evidence. Do not invoke tools, sibling skills or subagents, generate
media, extract frames, upload, register assets, save production files or approve
results. Missing visual evidence stays unresolved; never claim to inspect
media that was not available.

The caller owns authorization, exact model/operation/transport verification,
prompt review, request registration, generation, persistence and selection.
Prompt-only writing needs no credentials, project initialization or paid probe.
Retain the selected exact model; unknown controls block execution, not writing.

Use `seedream-character-sheet` for static identity design, `seedream-character-outfit`
for outfit-only still changes, `seedance-prompt` for ordinary scenes or source
edits, and `seedance-virtual-portrait` for supported reference preparation or
managed assets. These are caller handoffs, not skills to load or run here.

## Select The Mode

| Mode | Use | Keep separate |
| --- | --- | --- |
| `turnaround` | Requested views or a continuous 360-degree identity study | No automatic acting, speech, outfit change or split screen |
| `performance-card` | A reusable audition, with or without a requested turnaround | Stable appearance, selected mannerisms, current tactic and optional voice |
| `state-study` (experimental) | Explicit appearance changes or comparison of named states | Each resulting state needs its own selection before reuse |

An unspecified video sheet starts with an appearance-only turnaround proposal.
Disclose the choice; it does not authorize generation. Do not add performance,
voice or more clips merely because they might help.

Read [Prompt Patterns](references/prompt-patterns.md) for the selected
turnaround or performance-card mode, and
[Review And Handoff](references/review-and-handoff.md) before returning any
package. Read [State Studies](references/state-studies.md) only for that
explicit experimental mode or a requested appearance delta. Attribution and
evidence limits live in [Source Notes](references/source-notes.md).

## Establish Design Authority

1. Identify the character, selected outfit/state, upstream references and
   requested medium. Preserve supplied file/version/hash and selection evidence.
   A provisional source permits a provisional prompt, not invented approval.
2. List protected details: face geometry, head/body proportions, silhouette,
   hair, garment construction, local colors, materials and asymmetric marks.
   Use the supplied anatomy, including stylized fingers or nonhuman limbs.
   Do not inject photographic pores, glossy 3D shading or human anatomy into
   a drawn, cel-shaded, painted or otherwise locked design.
3. Map each reference to its authority and list established versus unknown
   views. Unseen surfaces are proposed design, not recovered ground truth.
   Ask when an unknown rear detail materially affects identity; otherwise
   label the completion provisional for review.
4. Prefer the intact design master for an intact full-body study. Do not
   animate a headless cleanup derivative by default, reconstruct a missing
   head without an authorized identity source, or remove heads from sequential
   video views. Preserve the cleaned image as a separate, role-specific asset.
5. Use one subject and one selected state per ordinary card. Several still
   views depict the same character, not several performers. Keep held props
   out of identity design; requested performance props remain separately
   identified and caller-selected under the existing prop threshold.
6. A character identity sheet is not a storyboard. Storyboard panels, grids,
   panel crops and animatics remain planning-only and are never bound as
   Seedance references, including after redraw or frame extraction.

## Design The Coverage

- Carry explicit view order, duration, framing, camera and sound locks. When
  none are supplied, propose one continuous full-body turn, readable margins,
  a relaxed neutral pose and a plain neutral studio with steady even light.
  No compulsory platform, aspect, clip length or speaking line.
- Choose the moving system: subject rotation with stationary camera, or a
  camera orbit around a stationary subject. Preserve an explicit selection;
  do not accidentally combine both and cancel the changing relative angle.
- For a full turn, describe front -> one profile -> back -> other profile ->
  front, preserving anatomical sides. A mark on the right sleeve stays on
  that sleeve even when its screen side changes. Specify a different start
  or partial turn when requested.
- Keep body and identity-critical extremities readable. Avoid unnecessary
  motion blur, reframing and cuts during the coverage segment. Frame size
  must make the requested detail visible; a full-body study does not by itself
  establish fine facial fidelity.
- Steady lighting means fixed lighting conditions, not frozen highlights as
  surfaces turn. Retain material response and selected art style.
- A 360-degree turn covers azimuth, not every elevation or hidden surface.
  Do not claim unseen soles, crown details, joints or occluded anatomy were
  established by the prompt.

## Add Performance Only Within Scope

For `performance-card`, consume the caller's supplied intent or performance
plan: pursuit toward a partner/situation, trigger, what is registered, readable
response, framing needs and end state. The caller composes `acting-direction`
and `seedance-acting-console` when needed. Do not invent backstory or an
emotion routine. Mood-only requests permit a provisional cue study.

An isolated audition can supply these facts inline; production performance
work retains the existing performance contract and applicable
`acting.plan_bound` review. A neutral geometric turn needs no invented acting
task; record justified non-applicability rather than treating all video as
exempt. Preserve quiet holds, restrained attention and deliberate non-response.

Separate the coverage segment from any requested closer audition. Return
timing conflicts rather than compressing a turn, swallowing a response,
shortening approved words or adding unrequested cuts. Timing estimates are
creative proposals, not frame-accurate controls.

Keep exact speech, language, register and pauses. Ask for material missing
speech choices; do not add a default language or line. Voice is opt-in, not
inferred from a moving mouth or a performance-card label. Native sound remains
sufficient unchanged; do not automatically mute, extract or replace it.
Requested silence is a scoped choice whose controls the caller verifies.

## Return The Package

Return only applicable fields:

1. **Scope and locks:** mode, character/state, protected design, sole authorized
   delta if any, source evidence and unknown views.
2. **Creative prompt:** one paste-ready prompt with reference authority,
   coverage, selected medium, applicable performance and sound intent.
3. **Ordered references:** per-type positions, roles and source selections.
   `@Image 1` and `@Video 1` are illustrative notation; use verified destination
   syntax or label it unresolved. Unprovided assets are slots, not bindings.
4. **Separate settings:** exact model, intended operation and supplied timing/
   aspect; distinguish requested targets from verified controls. For exact
   `dreamina-seedance-2-5-260628` and `dreamina-seedance-2-5-premium-260915`,
   the caller must use explicit `resolution: "480p"` and boolean `draft: true`
   for new generation, edits and retries. Missing native Draft controls are
   unresolved, never permission for ordinary 480p or direct final generation.
   Other exact bindings need their verified execution profile.
5. **Acceptance and unresolved requirements:** observable identity, coverage,
   state, performance and sound criteria; no fabricated review result.
6. **Reuse handoff:** a scene binding that names inherited appearance,
   performance and voice separately. The scene owns action, camera, pose,
   setting and dialogue unless specifically assigned otherwise. Recompute
   typed indices after changing the bundle; never rely on "same as last chat."

The caller registers prepared operations before submission, records native
draft task IDs, reviews actual outputs and selects before separately authorized
promotion within the applicable window. Default inline preflight and strict
review remain independent of approval mode. A prompt or provider success never
establishes approval, complete rotation, convincing acting or voice similarity.

Studio canon selection currently supports images, not typed video
representations. Do not put MP4 in an image-only `selected_variant`, claim
`lock-element` locked the card, or migrate production state. Return the video
selection/persistence gap to the caller; this skill does not implement that
runtime support. A video card is not automatically a managed Virtual Portrait.

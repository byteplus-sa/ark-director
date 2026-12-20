# Camera preset catalog

On-demand catalog for `seedance-camera-presets`. Read [the entrypoint](../SKILL.md)
for the Camera-block output grammar, parameter schema, locked-off and
named-move behavior, guardrails, and self-check. This reference lists the move,
technique, style, shot-size, angle, and framing vocabulary; it does not restate
the six-part formula, reference-role syntax, or audio syntax, which belong to
`seedance-prompt`.

- [Basic moves](#basic-moves)
- [Technique presets](#technique-presets)
- [Camera styles](#camera-styles)
- [Shot size + angle vocabulary](#shot-size--angle-vocabulary)
- [Framing templates](#framing-templates)
- [Composing framing with a move](#composing-framing-with-a-move)

## Basic moves

Adapt the phrase to the intended pace. Each basic move maps to the official
Seedance vocabulary (`push in`, `pull out`, `pan`, `lateral move`, `follow
shot`, `orbit`, `dolly out`, `tilt up`, `handheld shake`). Where a frame has
several subjects, still state **which subject** the camera follows, **where**
the movement begins, and **where** it ends.

| Preset | Canonical phrase template |
|---|---|
| Pan left | `Pan to the left across <subject or scene> at <speed>.` |
| Pan right | `Pan to the right across <subject or scene> at <speed>.` |
| Tilt up | `Tilt up from <subject or ground element> to <subject, ceiling, or skyline>.` |
| Tilt down | `Tilt down from <subject or high element> to <subject, floor, or ground>.` |
| Dolly in | `Dolly in toward <subject> at <speed>, ending at <shot size>.` |
| Dolly out | `Dolly out from <subject> at <speed>, pulling back to <shot size>.` |
| Optical zoom in | `Purely optical zoom in on <subject> from <starting shot size> to <ending shot size>; the camera stays in the same position on a locked-off tripod as the subject grows larger in frame.` |
| Optical zoom out | `Purely optical zoom out from <subject> from <starting shot size> to <ending shot size>; the camera stays in the same position on a locked-off tripod as more of the scene enters the frame.` |
| Dolly left / right | `Dolly laterally to the left/right, keeping <subject>'s <feature> framed.` |
| Truck left / right | `Truck laterally to the left/right at the same speed as <subject>, keeping <subject> sharp while <background> streaks past.` |
| Track / follow shot | `Tracking shot: move horizontally at the same speed as <subject>, keeping <subject> sharp while <background> forms motion blur.` |
| Orbit | `Orbit around <subject> <clockwise/counterclockwise> over <N> degrees, at <height or level>.` |
| Dive | `Dive toward <subject or ground feature> from <starting height>, plunging fast and pulling up before <impact point>.` |
| Crane up | `Crane up from a <low angle> on <subject> to a <high angle or overhead> view of <scene>.` |
| Crane down | `Crane down from a <high angle or overhead> view of <scene> to <subject level>.` |
| Jib up | `Jib arc up over <subject>, <left-to-right or right-to-left>.` |
| Jib down | `Jib arc down over <subject>, <left-to-right or right-to-left>.` |
| Static / locked-off | `Locked-off static camera on a tripod, no camera movement — only <subject> moves within the frame.` |

## Technique presets

These are the named cinematic techniques. Each row states the official
"What to Specify" contract from the `seedance-prompt` popular-techniques
table, then gives a canonical phrase template that satisfies it.

| Preset | What to specify | Canonical phrase template |
|---|---|---|
| Dolly zoom | Subject size to preserve; whether background moves closer or farther | `Dolly zoom on <subject>: keep <subject>'s size constant while the background <moves closer / compresses behind them> (or <pulls farther away / expands>).` |
| Crash zoom / rapid zoom | Target subject; sudden speed; optional timestamp | `At <N>s, crash-zoom rapidly in on <subject>, the frame snapping inward in one aggressive push.` |
| Continuous whip pan | Trigger, direction, landing, hold | `On the chime, whip right from the clock to the bell, settle on the bell and hold in the same take.` |
| Whip-pan transition | Trigger time, direction, occluding element, continuation | `Whip-pan transition: at <N>s, move the camera rapidly to the <left/right>. Cut when the foreground <occluding element> fully covers the frame, then continue moving <direction> at a similar speed in the next scene.` |
| Aerial reveal | Viewing height, movement direction, area to reveal | `High aerial view at <height> above <scene>; the camera <moves direction> and gradually reveals <area>.` |
| FPV path | First-person flight/traversal path, speed, turns | `First-person view flying <path>, at <speed>, banking <left/right> through <turns or waypoints>.` |
| Bullet time | Camera orbit direction around the frozen subject | `Bullet time: the camera orbits <clockwise/counterclockwise> around <subject> while the action is frozen. Timing (freeze duration, end state) belongs to seedance-pacing-presets.` |
| Handheld | Subject being followed; amount of shake | `Handheld camera following <subject>, with <slight/moderate/heavy> shake.` |
| One-take | Subjects, spaces, and events the camera passes through in order | `One-take shot: the camera passes through <subject or space A> as <event A>, then <subject or space B> as <event B>, then <subject or space C> as <event C>, with no cuts.` |

Rack focus is a focus change, not a camera move: the lens preset skill owns its
wording and scoped historical evidence. Preserve requested focus planes and
endpoints; post defocus is an unselected alternative requiring authorization.

For a technique not in the table, follow the uncommon-cinematography-terms
recipe from `seedance-prompt`:

> **Cinematography Term + Target Subject + Visual Change + Foreground/Background Relationship + Direction or Speed**

## Camera styles

Camera styles are optional ingredients, not a purity rule. Use one treatment,
a compatible compound treatment, a custom path, or ordered style transitions
according to intent. Within the same interval, directions must be compatible:
orbiting while rising and tilting down can work together; a physically fixed
tripod and a physical orbit cannot. Return conflicting locks for clarification.
Across intervals, mark the handoff: controlled observation can become frantic
handheld at a story event without imposing that change on every clip. Preserve
an explicit single-style request, including its slow or quiet qualities.
Each shot in a clip that cuts retains its own move, size and angle.

| Style | Camera-treatment block |
|---|---|
| Auto | `Use a natural camera treatment that best fits the action and scene.` |
| Classic Static | `Classic static camera: locked-off, tripod-mounted, composed frames with minimal movement; all motion happens within the frame as subjects move through it.` |
| Silent Machine | `Silent machine camera: smooth, precise, mechanical gimbal moves that glide almost invisibly; neutral and unobtrusive, never drawing attention to itself.` |
| One Take | `One-take camera: a single continuous unbroken shot with no cuts, following the action through every space and event from start to finish.` |
| Epic Scale | `Epic-scale camera: vast wide establishing shots with sweeping aerial and crane reveals at <speed>, dwarfing the subject in a grand, spacious frame.` |
| Intimate Observer | `Intimate observer camera: close-ups and gentle handheld moves that stay near the subject, quiet and personal, capturing small gestures and expressions.` |
| Impossible Camera | `Impossible camera: surreal paths and extreme angles a physical camera cannot take, gliding through walls and over objects with weightless freedom.` |
| Documentary Snap | `Documentary snap camera: observational and spontaneous, naturalistic handheld with reportage framing and a sense of real, unstaged life.` |
| Raw Chaos | `Raw chaos camera: aggressive handheld with fast, erratic, disorienting moves that amplify the energy and instability of the scene.` |
| Dreamy Flow | `Dreamy flow camera: slow, floating, gently drifting moves with soft graceful motion and a calm, weightless feel.` |

## Shot size + angle vocabulary

Select from this vocabulary when filling the shot-size and angle knobs. Shot
sizes and `low angle`, `overhead view`, and `first-person view` are official
Seedance terms; `high angle`, `eye level`, and `Dutch angle` are common
cinematography additions — safe to use, but not in the official vocabulary list.

| Parameter | Options |
|---|---|
| Shot size | extreme wide shot, wide shot, medium shot, close-up, extreme close-up |
| Angle | low angle (official), high angle, overhead view (official), eye level, Dutch angle / canted angle |
| Viewpoint | first-person view (official), third-person observer |
| Framing | single, dirty single / over-the-shoulder, two-shot, three-shot, group shot, over-the-shoulder, over-the-hip, point of view, insert (common film language, not official) |

**Dutch angle template:** `Dutch angle on <subject>: hold the camera rolled
<clockwise/counterclockwise> so the horizon stays visibly diagonal, framing
<shot size>.` State a mild or pronounced cant when relevant. A held cant is an
orientation, not a rolling camera move; describe a changing roll separately and
check its compatibility with the full coherent path, not a numeric move limit.
It may accompany compatible movement, such as a slow dolly in. These additions
are prompt-authoring heuristics, not verified model controls or guarantees of
simulated optics.

## Framing templates

Framing places subjects in the frame and says how many are featured. Choosing
the right framing for a beat belongs to the shot-design skill's framing
reference; this section only words it. Name each subject and its screen side
as frame-left or frame-right so the model has positions to place (it reads
"her left" as the character's own side), and keep the foreground subject of an
over-the-shoulder or over-the-hip shot soft and unfeatured. These are
prompt-authoring heuristics, not verified model controls: check an authorized preview
before relying on one.

| Framing | Template |
|---|---|
| Single | `Single shot of <subject>, <shot size>, <angle>, with <subject> alone in the frame.` |
| Dirty single / over-the-shoulder | `Over-the-shoulder shot from behind <foreground character>: their shoulder and the back of their head sit soft and dark at frame-<left/right>, while <subject> is sharp and facing the camera, <shot size>.` |
| Over-the-hip | `Over-the-hip shot: the hip and hand of <foreground character> sit soft in the frame-<left/right> foreground, while <featured character> is sharp in the middle distance, <shot size>, <angle>.` Preserve approved blocking; neither a height difference nor a power imbalance is required. |
| Two-shot | `Two-shot: <A> frame-left and <B> frame-right, both fully in frame and in focus, <shot size>, <angle>.` |
| Three-shot | `Three-shot: <A> frame-left, <B> in the center and <C> frame-right, all in focus, <shot size>.` |
| Group shot | `Group shot of <group> arranged <layout>, with <front subject> nearest the camera, <shot size>.` |
| Point of view | `Point-of-view shot, first-person view from <character>'s eyes: the frame shows <what they see> and <the hands or limbs they would see>, <shot size>.` For an object, `Point-of-view shot from <object> as it <moves>`. Clarify the viewpoint; look/reaction shots are optional, not extra coverage to add automatically. |
| Insert | `Insert shot: <detail> fills the frame, <shot size>, <held or one named move>.` Add a face only when the beat needs it. |

## Composing framing with a move

A framing template supplies the featured subjects, their screen sides, the
shot size and the angle. When a move is also wanted, write the move first and
the framing clause after it, and state shot size and angle once:
`Use <move>, <framing clause without its own size and angle>, <angle>, <speed>.`
A framing-only block is allowed when the shot is held: end it with an explicit
static hold (`held static`) so the missing move is a recorded choice.

Example: `Use a slow push-in, over-the-shoulder shot from behind Ben: his
shoulder and the back of his head sit soft and dark at the left of the frame
while Marta is sharp and facing the camera, medium close-up, eye level, ending
on a static lock.`

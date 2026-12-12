# Video-lock prompt contract

The blockout prompt dresses the world; the previz owns motion, camera, cuts, and
timing. Generate subject mapping, timing, and motion acceptance from the current
validated blockout manifest when one is available. Eleven blocks, in order.
Fill every `<placeholder>`; drop a block only when the shot genuinely has no
content for it.

## Template

```text
ACTIVE REFERENCES
@Video 1 = <previz role: blocking master, measured duration, frame-aligned>. It defines the
ENTIRE camera path, cut timing, blocking, and the position/role of every figure.
It is the SOLE authority for motion and placement. Do NOT take material,
texture, color, lighting, or set design from it.
@Image 1 = <Subject A>. Defines <identity/wardrobe/structure> only. Pose,
background, and lighting not inherited.
@Image 2 = <location or style>. Defines <materials, palette, mood> only. Camera
angle and composition not inherited.

VIDEO LOCK
Every output frame corresponds 1:1 to the same-timestamp frame of @Video 1:
same camera, framing, cuts, object positions and trajectories. If any text in
this prompt disagrees with @Video 1 about motion, framing, direction, timing, or
placement, @Video 1 wins. Re-dress, never re-imagine: no added, dropped, merged,
or re-timed shots.

DUMMY MAPPING
<Manifest proxy ID, geometry, color and facing> = <mapped subject and
appearance reference>. Repeat for each proxy. Inherit only position, scale
and motion from the proxies.

LOCATION MAP
<Time range> = <location and transition from the cut plan>. Preserve the
recorded order including any intentional returns.

RULES
Exactly <N subjects>. <Ordered events and persistent visible states>.
Nobody enters frame except where @Video 1 stages an entrance.

ACTION TIMING
<stage 1 (0-8s)>: <one event + visible end state>.
<stage 2 (8-12s)>: <one event + visible end state>.
<final stage>: <closing event + final visible state>.

MOTION ACCEPTANCE
<motion-check-id>: <observable direction, distance, contact, rotation, occupancy,
or end-state rule from the blockout manifest>. The camera cannot substitute for
required subject movement.

DIALOGUE NEVER CREATES SHOTS
Spoken lines happen inside @Video 1's takes exactly as blocked — no cutaways, no
reverse shots, no new close-ups. A line marked off-screen stays off-screen.

ENDING LOCK
The film ends on @Video 1's final frame. Preserve the blocked final state.

AUDIO (when relevant)
[Dialogue] <approved verbatim lines with speaker and timing>.
[Sound design] <authorized ambience, effects or score>.
[Timed accents] <cue and timestamp from the motion plan>.

HOLD FOR THE FULL TIMELINE
@Video 1 camera path 1:1. <Countable rules repeated>. <Identity> constant.
<World> in every frame; no subtitles, no watermarks.
```

## Fill rules

- **ACTIVE REFERENCES** — each entry says what it defines AND what it does not
  inherit. A sheet that says only "reference" is under-specified.
- **VIDEO LOCK** — always name the exact correspondence ("1:1", "frame-aligned")
  and the tiebreak ("the video wins"). This is the block that stops the model
  re-choreographing.
- **DUMMY MAPPING** — the model must never guess which proxy is which subject.
- **LOCATION MAP** — use measured times for each location.
- **RULES** — only numbers the model can count. Avoid vibes; use counts and
  orders.
- **ACTION TIMING** — one primary event + one visible end state per stage; end
  states carry running counts when relevant.
- **MOTION ACCEPTANCE** — copy observable rules from the current validated
  blockout manifest. Do not invent measurements or replace subject movement
  with camera movement. Use motion criteria as review targets, not a claim that
  Seedance guarantees frame-exact reproduction.
- **DIALOGUE NEVER CREATES SHOTS** — critical for multi-character scenes; the
  model's reflex is to cut to the speaker.
- **ENDING LOCK** — prevents the model inventing a new closing shot.
- **AUDIO** — preserve source audio and keep suitable native sound, including
  wordless effects, ambience or score. Align accents to the action timestamps.
  Use picture-only generation only for an authorized silent, exact-master
  or separate-post route with verified controls. Inspect the actual audio.
- **HOLD** — the compact seal that re-pins video lock, counts, identity, and
  world against late drift.

## Style swap (car-commercial pattern)

When one previz renders in multiple styles, keep the structural blocks identical
(VIDEO LOCK, DUMMY MAPPING, LOCATION MAP, ACTION TIMING, ENDING LOCK) and swap
only the dressing blocks: ACTIVE REFERENCES (style master vs. atmosphere
master), the world/materials descriptions, and AUDIO. The structure never
changes; only the skin does.

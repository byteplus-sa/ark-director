---
name: seedance-pacing-presets
description: Write Seedance timing direction for held shots, steady motion, changing rhythms, speed ramps, time treatments and cuts.
---

# Seedance Pacing Presets

Describe the rhythm the viewer should perceive. Let a held shot breathe,
keep equal intervals when requested, or combine different rhythms across a
clip. Anchor a change to an observable event or a supplied timestamp. Plain
timing is enough. The caller can compose it with `seedance-prompt` for the
selected model.

Preserve requested timing and coherent choreography. Actor speed, camera speed
and edit rhythm can differ. For progressive change, describe which region
crosses a boundary and what changes while the movement continues. A capture
showing poor readability can support an optional adjustment. Keep estimates
provisional until the actual performance or sound is available.

Use [time treatments](references/time-treatments.md) for a named ramp, freeze,
time-lapse or progressive transition. [Cut and transition prompts](references/cut-transitions.md)
cover picture boundaries and sound bridges. [Assembly cuts](references/assembly-cuts.md)
describe the material needed on both sides of an exact cut. A source timing
conflict or an observed miss can justify a proposal; the user’s cut or
one-prompt constraint still governs the handoff.

Return the timing phrase or, for a timed sequence, its ordered intervals.
Keep generation parameters with the caller.

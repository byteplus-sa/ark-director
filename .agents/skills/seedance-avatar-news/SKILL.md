---
name: seedance-avatar-news
description: >-
  Produce a sourced vertical news explainer or batch of short-form options
  with an approved avatar, official B-roll, timed captions and a Studio edit.
  For standalone presenter takes use the avatar capability.
---

# Seedance Avatar News

Build a **9:16 explainer** using the selected presenter and optional voice
reference. Choose split-screen, full-screen or framed-card layouts from the
brief. Add captions, labels and badges in post. Use real official footage for
branded products.

## Hard rules

1. **Never generate footage of a real branded product.** B-roll comes from the
   company's official channels or press kit, logged with URL, time range,
   SHA-256 and usage basis. Generated B-roll is allowed only for generic,
   non-branded concepts. Downloading footage does not grant reuse rights, so
   the user clears the usage basis before anything is published.
2. **Every number in the script is sourced** from at least two independent
   sources, saved in `topic.md`.
3. Only choose topics that have official footage available. Check this
   before writing.
4. **Shared state is serialized.** The main agent owns the project
   `task_ids.json` and the Studio project (pre-Studio canvas: the `showcase-html`
   canvas). Option agents report IDs and results back; they never write shared
   files.
5. Keep renders private unless the presenter signs off, and use the
   platform's AI-content disclosure when posted (a real person's likeness).

## Project layout

```
<project-root>/
  studio/                     HyperFrames Studio project (pre-Studio canvas: showcase.json, index.html canvas)
  task_ids.json               project task registry (main agent only)
  references/                 ref_01_<source>.mp4, frames/contact.jpg, ref_voice-isolated.wav
  elements/<id>/              avatar assets from seedance-ai-avatar
  options/BRIEF.md            format spec + locked asset paths and hashes (read-only for option agents)
  options/<a|b|…>/            topic.md, script.md, prompt_s01_sh010_t01_vNN.md, request_*, review_*,
                              s01_sh010_t01_vNN.mp4, qa/, broll/ (+PROVENANCE.md), edl.json,
                              s01_render_v01.mp4, contact_s01_render_v01.jpg, NOTES.md
```

## Stages

### 1. Reference format
Use only the current supplied reference and explicitly selected avatar assets;
do not inherit footage, voice, wardrobe or source claims from a prior run.
Inspect the supplied local short or acquire an authorized remote copy with
`yt-dlp`. Watch and listen to the reference. Use a 1-frame-per-2s contact
sheet only for appearance. Write `options/BRIEF.md` covering: layout beats (split, full, card),
caption style and position, badges, backdrop, wardrobe, framing, gestures,
delivery, language, register, approved caption case, font, and the script shape.
Without a supplied reference, confirm a news layout from the edit recipes rather
than claiming to have inspected a source. Add the locked avatar asset paths and
hashes; resolve expiring transport URLs only when submitting.

### 2. Topic and script (per option)
Research a real story from the last ~4 weeks in the presenter's niche.
Confirm every fact with at least two sources. Fit the requested duration using
a timed read in the approved language and register, with
[the script formula](references/script-formula.md). The 50–60 word, 25–29 s
example is not a cross-language rate. Preserve approved wording and case in
caption chunks.

### 3. Talking-head take (per option)
Follow `seedance-ai-avatar` stages 4–5 for the approved script. Register each
operation before submission and save returned IDs immediately. For new
Seedance 2.5 takes use 480p with boolean `draft: true`, then promote only
a selected Draft by `draft_task_id` and inspect the final. Use a 1:1 locked take for an all
split-screen edit, or a 9:16 camera-beat take when the edit goes full-screen
on the presenter.

### 4. B-roll
Download official footage with `yt-dlp` from the company channel, launch
event, or press kit. Pick 1.2–3s moments per script beat and note the
in-points. Crop around burned-in subtitles. Record everything, including the
usage basis, in `broll/PROVENANCE.md`.

### 5. Edit
Get word timings with `stt_words.py`, write a contiguous `edl.json`, and
build the edit with `uv run …/scripts/render_short.py`. The details are in
[edit recipes](references/edit-recipes.md). The script validates the EDL, then
builds layouts, the framed card, caption pills timed to the speech and badges.
It stream-copies the take's audio unchanged, including an independent audio
tail, and preserves silent inputs without adding sound. No normalization or
fade is applied; incompatible audio codecs require a separately approved
delivery adaptation. Check actual picture and speech sync by watching and listening even when frame counts pass. In a Studio project,
place the edit as a clip and render with `studio_project.py render`.
For a pre-Studio canvas project retain its existing delivery path.
Make a 12-frame contact sheet and write `NOTES.md` (topic, script, task IDs,
QA, defects).

### 6. Review
The main agent records each take and render in the manifests, runs
`studio_project.py sync`, and opens the project in Studio; see the
[production policy](../../contracts/production-policy.md). Pre-Studio canvas
projects add them to the `showcase-html` canvas and open it locally.

## Parallel options

Finish the avatar, its gates, and the reference brief in the main thread,
since they are shared and approved. Then give one sub-agent per option
exclusive ownership of `options/<x>/` for stages 2–5. Vary the options on
topic and on edit style, for example a faithful split-screen and a dynamic
remix. The main agent registers every provider task, reconciles restarts,
runs final QA, and syncs Studio (pre-Studio canvas: updates the canvas).

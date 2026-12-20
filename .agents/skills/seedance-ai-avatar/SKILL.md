---
name: seedance-ai-avatar
description: >-
  Create a reusable presenter avatar and lip-synced Seedance talking-head takes. Use a selected portrait or character sheet and optional voice reference to deliver a new script.
---

# Seedance AI Avatar

Builds a reusable presenter from a **portrait or character sheet**
and an optional **voice clip** to make **talking-head takes** of the supplied script.
This skill does not write topics, source B-roll, or edit. Its output is a take
that a downstream workflow such as seedance-avatar-news cuts into a finished
video.

## Hard rules

- Use the selected portrait, video frame or character sheet in a supported image role.
  A direct photo can be used for a single take. Build a sheet when multiple views or wardrobe continuity matter.
  See [likeness and inputs](references/likeness-and-inputs.md).
- If the provider rejects an input, report its error and stop that submission.
- For a particular voice, use the selected reference in the supported audio role.
  Bind it for timbre, accent and pacing only. The script supplies the words.
- **One paid submission per take**, registered and resumed under the
   workspace production policy. A sub-agent reports job and provider task IDs
   to the main agent, which owns `task_ids.json`; after an MCP restart resume
   the provider task ID rather than resubmitting.
- Seedream and Seedance prompts receive the configured default inline or strict prompt review before submission.
- For a requested publication, use the destination’s AI-content disclosure.

## Element layout

```
projects/<slug>/elements/<id>/
  refs/ref_NN_<source>-<desc>.<ext>      presenter reference photos
  refs/ref_voice-timbre.wav              8–15s isolated voice (+ ref_voice-timbre-long.wav)
  prompt_char_<id>_turnaround_v01.md
  char_<id>_turnaround_vNN.png           generated sheets; one selected
  element.md                           descriptor, outfit, scene-only props, voice, selected_variant
  PROVENANCE.md                          reference sources, hashes and production decisions
```

## Stages

### 1. Photos
Use the supplied portrait. For a multi-view sheet, select complementary photos or video frames. Creator sites often mix in guest photos, so pick from an
indexed contact sheet, using the reference video frames as ground truth. Crop
the presenter out of split-screen frames for a clean wardrobe and setting ref.

### 2. Character sheet (when needed)
Write the prompt with `seedream-character-sheet` (I2I): headshot for face,
reference crop for wardrobe, mid shot for build. Put the on-camera outfit on
the sheet, for example a sweater and a watch. Keep scene-only props
such as a lav mic off it. Honor the requested sample count, otherwise produce one in default mode or propose three in strict mode. Compare with the real headshot and record a mode-authorized selection. Record `selected_variant` in `element.md`.

### 3. Voice clip (when requested)
Separate the presenter's voice from their own video and cut an 8–15s clean
clip at a natural pause. See [voice reference](references/voice-reference.md).

### 4. Talking-head take
Write the prompt from
[the talking-head templates](references/seedance-talking-head.md):
- **1:1 locked** take when the presenter will sit in a split-screen or card.
- **9:16 camera-beat** take when the edit goes full-screen on the presenter.

Verify speech, audio reference and watermark controls for the selected route.
Retained regular 2.5 and covered Premium bindings require `resolution: "480p"`
and boolean `draft: true` first. Other models follow the execution profile.
Ordinary takes omit all Draft controls and cannot be promoted. Use a fresh
final after selection where preview is required. Promote by `draft_task_id`
only for a selected eligible native task with verified promotion support.

Estimate duration from measured delivery or a native-language-informed read,
including pauses, onset and tail, within the supported clip length. About
2.2 words/s is an English planning estimate, not a universal gate; allow roughly
1 s for onset and at least 0.4 s of tail initially, then check actual delivery.
Preserve the requested language and exact script; propose retiming or splitting
before an authorized rewrite. Without delivery evidence, timing is provisional.
The caller owns prompt-review, saving the
request JSON, a single submission and polling the provider task.

### 5. Take QA
- Compare a contact sheet against the selected sheet: face, hairline,
  wardrobe, accessories, props.
- Run `speech_to_text` on the take audio and diff it against the script. No
  words from the voice clip may appear. Keep the word timings for captions.
  Repeat the transcript and lip-sync checks on the actual final. Its sound
  and timing may differ from the preview.
- Check lip-sync on close frames and on plosives, and that the last word ends
  before the clip does.
- Listen for music or a second voice: native audio can add them despite a
  room-tone-only line.
- Voice resemblance: do a rough pitch comparison and explicitly ask for a
  human listen.

At most one retake, and only for a clear defect. Tell the user why before retaking.

## Known failure modes

| Symptom | Fix |
|---|---|
| `PrivacyInformation` on submit | Report the provider error. Do not alter or swap inputs to get past it. |
| Sheet panels leak in (grey bg, full-body pose) | "Use only face, hairstyle, skin tone, build and outfit; do not use the grey background, panel layout or standing pose" |
| Mic or accessory missing | Name it in both scene and subject text and QA it. It cannot come from the sheet. |
| Words from the voice clip spoken | Strengthen the timbre-only binding and keep the clip ≤15s |
| Voice resemblance weak | Retake with the 15s alternate clip |
| Last words clipped or rushed | Measure delivery, onset and tail; preserve the exact script and propose retiming or splitting before authorized rewrites |
| Gesture on the wrong hand | Name each hand by anatomy plus frame side ("his right hand, frame-left") |
| Background job lost after MCP restart | Check `.artifacts/` for newer files, then poll the provider task ID |

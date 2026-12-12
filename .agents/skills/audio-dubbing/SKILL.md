---
name: audio-dubbing
description: >-
  Dub audio or video with Seed Audio 1.0 (TA2A), preserving the selected
  speakers and dialogue timing in translation. Use for voice-preserving
  localization, mixing or muxing a dub. Excludes generic TTS and visual lip edits.
---

# Audio Dubbing

Create a translated audio track from source media and a verified
target-language script, preserving the intended voices and timing. Optionally
mux it onto the original video. This is a standalone capability using
generation and media tools; sibling skills are optional caller-level
composition hints.

## Scope and inputs

Use for language dubbing, dialogue replacement, and localization with the
source voices. Inputs are a readable source audio/video file, a translated
script (plain text, SRT, or VTT), target language,
and any supplied speaker identities or pronunciation requirements. Project
work follows `project.md` approval mode for the creative script decision.

This workflow copies video frames. It does not re-render mouth movement or guarantee lip synchronization. Transcription-only work, generic TTS, soundscape composition, and visual editing belong to their respective capabilities.

Finalization alone does not select this workflow. Native generated audio is
sufficient unchanged. For mispronounced words, report the affected span and
obtain a scoped repair or retake decision; do not impose word surgery, pitch
matching, fades or normalization. An explicitly requested dub follows its
approved words, voice, timing and preservation constraints.

## Load only the needed reference

| Task mode | Bundled guidance |
| --- | --- |
| New dub: source, speakers, references, prompt | [Preparation](references/preparation.md) |
| Submit, recover, download, mix, or mux | [Generation and assembly](references/generation-assembly.md) |
| Long source, many speakers, prompt budget, pronunciation | [Extended dubbing](references/extended-dubbing.md) |
| Speaker attribution needs detail | [Character identification](references/character-identification.md) |
| Need a starting prompt structure | [Prompt templates](references/prompt-templates.md) |
| Language-specific pronunciation | [Language reference](references/language-reference.md) |

Do not load every reference for a simple mix or mux request.

## Procedure and gates

1. Probe source streams/durations, measure the whole original soundtrack (see [Keep the source soundtrack](#keep-the-source-soundtrack)), and verify the target script. Preserve
   user-locked dialogue and speaker information. In project work,
   the script choice is confirmed after semantic review under the project's
   `approval_mode` ([Production policy](../../contracts/production-policy.md)). A missing script
   decision or unresolved speaker assignment blocks
   dependent generation, not read-only source analysis.
2. Plan source segments at dialogue boundaries. Include overlap and encoding padding in reference limits. Record each actual start/end and measured clip size/duration before uploading.
3. Write prompts with the exact authorized voice descriptors, explicit speaker attribution, and timestamps relative to each segment's real start. Shorten only unlocked prose; split if locked content exceeds the tool's budget.
4. Freeze the exact prompt beside the planned output and hash it with the
   ordered references. The caller checks scope, capabilities and bindings
   inline. Strict mode or an explicit review request adds `prompt-review`.
   Satisfy required rules in either mode and register project operations
   with `prepare_request.py --register` before submission.
5. Submit once using the resolved tool contract. Persist returned IDs immediately. An ambiguous submission enters `submission_unknown`; reconcile it rather than automatically retrying. A known ID resumes polling; a completed artifact with a download failure resumes downloading.
6. Download each output locally and verify dialogue completeness before timing adjustments. Mix at recorded absolute offsets, then probe and decode.
7. For video, use the verified mux helper. Inspect actual audio/video timing
   and listen to the final mix. Record outputs as `review`; in project work, a
   mode-authorized, hash-bound decision may approve only a passing result. In
   `ask_for_approval`, show the recommendation and wait for the user.

MCP is the durable in-agent generation path. Equivalent Ark CLI fallback follows the same preflight and recovery contract; changing transport never authorizes a duplicate uncertain submission.

## Planning limits

These are the existing Seed Audio workflow defaults, not fresh provider verification. Resolve the current tool schema and capability evidence before generating; resolve current pricing separately when estimating spend.

| Parameter | Planning default |
| --- | --- |
| Prompt budget | 3,000 characters |
| Generated duration per call | Up to 120 seconds |
| Reference clips per request | Up to 3 |
| Each encoded reference | At most 30 seconds and 10,000,000 bytes |
| Timestamp guidance | Approximately 100ms; verify actual delivery |

Reference and generation segmentation are different constraints. A source exceeding the reference limit needs eligible reference excerpts; a generation exceeding the output cap needs multiple passes. This workflow commonly generates independently per reference segment and assembles at absolute offsets. Do not concatenate overlapping clips.

Compression alone does not make a 60s reference eligible. An MP3 requested at exactly 30s can exceed 30s after codec padding. Probe actual encoded clips and their sizes.

## Safe assembly commands

For authorized offset mixing or muxing, use the [assembly recipes](references/generation-assembly.md#offset-mixing).
Resolve `scripts/` from this skill directory. The helpers need Python 3.10+,
FFmpeg and ffprobe. Choose distinct output paths for independent takes.

Use the timing muxer only when the requested dub explicitly authorizes fitting
generated dialogue to the source picture. It is not a finalization helper for
native audio or exact supplied masters. Technical duration agreement cannot
establish correct words, voice identity, seam quality, or lip movement.

## Keep the source soundtrack

The dub prompts ask for dialogue with the source room tone, so the generated
segments carry no music or effects. Muxing them alone replaces the whole
soundtrack, and a dialogue-only replacement of a video with music or effects is
a rejected result.

1. Before generating, measure the **whole** original, not its opening seconds:
   per-0.5 s RMS of the full track, an ASR transcript with word times of the
   video's own audio, a list of non-voice sounds (music, effects, room tone),
   and its integrated loudness.

   ```bash
   ffmpeg -v error -i source_video.mp4 -map 0:a:0 \
     -af "asetnsamples=n=22050,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=rms.txt" \
     -f null -
   ffmpeg -nostats -i source_video.mp4 -map 0:a:0 -af ebur128=framelog=quiet -f null - 2>&1 | grep -E '^ +I:'
   ```

   Set `n` to half the source sample rate for 0.5 s windows.

2. When the list contains music or effects, separate the source into a voice
   stem and a background stem with an available separation tool, then add the
   background stem to the offset mix as one more input at offset 0
   (`'background.wav:0'`). Separation quality varies by source; listen to the
   background stem for voice residue before using it. This route is a
   recommendation, not yet verified in this bundle. With a background stem,
   ask the dub prompts for dry dialogue; prompts that request source room tone
   would double it.
3. Inspect levels without modifying them. Gain matching or normalization is
   applied only when explicitly requested or approved, not before every mux.
4. After muxing, assert the picture is untouched: the video stream MD5 of the
   output equals the source's.

   ```bash
   ffmpeg -v error -i source_video.mp4 -map 0:v:0 -c copy -f md5 -
   ffmpeg -v error -i video_dubbed.mp4 -map 0:v:0 -c copy -f md5 -
   ```

5. Compare the result with step 1: every listed non-voice sound is still
   present and the RMS profile between lines matches the original's level.

## Output contract

Use existing project scene/shot organization; do not invent a new `original/` production tree:

```text
scenes/scene-01/s01_sh010/
  ref_source_audio_v01.wav
  dlg_s01_sh010_<language>_t01_v01.wav
  prompt_dlg_s01_sh010_<language>_t01_v01.md
  s01_sh010_t01_v01.mp4
  shot.md
```

Record the exact prompt snapshot/hash, ordered source/reference paths/hashes, source offsets, submitted parameters, operation/task/artifact IDs, local output path/hash/size, measured streams/duration, and review status in the existing manifests/registry. Keep user-selected takes and immutable snapshots intact.

## Delivery checks

- Probe and decode every delivered audio/video file.
- Verify all approved dialogue, speaker assignments, pronunciation, and pacing against source/script. Use a timed transcript to locate mismatches, then listen against the approved script. Obtain native-speaker review for uncertain accent or pronunciation.
- Confirm the source's music, effects and room tone survive in the delivered mix and the video stream MD5 is unchanged.
- Listen to overlap seams for duplicated speech, clipping, phase changes, and abrupt room-tone transitions.
- For muxed output, check start, middle, end, and scene transitions. Describe it as a dubbed audio overlay when original lip movement remains.
- Deliver local files with reproducibility metadata and record unresolved creative checks explicitly.

## Sources

The [Seed Audio API reference](https://docs.byteplus.com/en/docs/byteplusvoice/seedaudio-01) and [pricing page](https://docs.byteplus.com/en/docs/byteplusvoice/audiopricing) are verification starting points, not evidence of a live check in this skill.

## Caller composition hints

`audio-split` can prepare subtitle-aware source references; `seed-audio-prompt` covers broader audio prompting; `seed-audio-commercial` covers full soundscapes; a requested Seedance edit can re-render video lip movement. These are independent capabilities, not required skill imports.

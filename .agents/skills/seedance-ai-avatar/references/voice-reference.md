# Voice reference

For a requested voice clone, use the selected reference in the form the audio operation accepts.

## Isolate the voice

Check that the selected connection supports upload and VOD separation.
If unavailable, use an authorized isolated clip or report the missing
capability. Do not assume that a generation connection includes VOD.

1. Where available, use `media_upload` with `media_type: video` and TTL
   of at least 3600s for asynchronous fetching.
2. Call `vod_separate_audio` with `video_url`, `scene: "Audio"` and
   `output_format: "wav"`. Save the returned task ID immediately.
3. Poll `vod_get_audio_separation` by that ID. Use a legacy
   `ark_job_submit` / `ark_job_get` wrapper only where the connected
   schema offers it and requires it for persistence. Download the `voice`
   track to `references/ref_voice-isolated.wav` and check SHA-256 against
   the persisted artifact.

## Cut the clip

Find natural pauses:

```bash
ffmpeg -i references/ref_voice-isolated.wav -af silencedetect=n=-40dB:d=0.25 -f null - 2>&1 | grep silence_
```

Choose `START_S` and `DURATION_S` from the inspected recording's pause
boundaries. Set `FADE_START_S` to the excerpt duration minus the chosen
`FADE_DURATION_S`, without fading a spoken word. These are measured inputs,
not fixed timestamps from another recording. Set a new `OUTPUT_AUDIO` path.
Cut at a pause, mono 48 kHz, normalised:

```bash
ffmpeg -n -i references/ref_voice-isolated.wav -ss "${START_S:?}" -t "${DURATION_S:?}" -ac 1 -ar 48000 \
  -af "loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=out:st=${FADE_START_S:?}:d=${FADE_DURATION_S:?}" \
  "${OUTPUT_AUDIO:?}"
```

Use an alternate selected excerpt only when its audio role is supported. Report any provider rejection.

## Binding

Use the supported voice binding for the selected recording.

Put the full new script in the `{}` dialogue block and state the language
("Dialogue language: <requested language and accent>").

## QA

- Compare the take with the approved script. Use authorized ASR when
  available and verify by listening. Report unresolved words.
  No words from the reference clip may appear.
- Compare median pitch as a rough check (e.g. with a `librosa`/`parselmouth`
  one-off). A human listen is still required, so say so in the take report.

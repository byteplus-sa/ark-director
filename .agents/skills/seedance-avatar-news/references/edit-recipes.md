# Edit recipes

## 1. Word timings from the take

For an authorized transcription, verify the selected tool's input format.
For a 16 kHz mono PCM analysis copy, run from the option directory after
creating `qa/`. Leave the source take unchanged.

```bash
ffmpeg -i s01_sh010_t01_v02.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le qa/s01_sh010_t01_v02_16k.wav
```

Use the connected speech recognition operation under the
[routing contract](../../../contracts/routing.md). Use a job wrapper only
if offered by the live schema. Keep local paths local unless the selected
transport can read them. For hosted Seed ASR use an authorized public HTTPS
audio reference, request `show_utterances` and poll the accepted task to
success. Select the intended channel from `results[]` and save that item
as `qa/stt_result.json`. A legacy `TranscriptionResult` with
`utterances[].words` also works. Resolve missing or negative word offsets
before flattening. From the repository root set `OPTION_DIR` to the
option directory and flatten the result. Use the approved words for captions
and the new timestamps for their positions.

```bash
uv run .agents/skills/seedance-avatar-news/scripts/stt_words.py "$OPTION_DIR/qa/stt_result.json" "$OPTION_DIR/qa/stt_words.json"
```

The script prints `index start-end word`. Map caption chunks to those
indices. STT can merge or split tokens ("12 inch", "1995"), so always build
the chunks from this printout, never from the script.

## 2. Build the edit

`render_short.py` builds the edit. For Studio projects, place its output in Studio as a clip and produce the deliverable with `studio_project.py render`
(see the [production policy](../../../contracts/production-policy.md)); the
script's own file is not a delivery master.

```bash
uv run .agents/skills/seedance-avatar-news/scripts/render_short.py "$OPTION_DIR/edl.json"
```

`uv run` installs the script's inline dependency (Pillow). ffmpeg and ffprobe
must be on PATH, but libass and drawtext are not needed. Output: 1080×1920,
29.97 fps, H.264 CRF 17, stream-copied native audio, plus `<out>_cues.json`.
The EDL `end` controls picture only; the full audio stream and any independent
tail remain unchanged. Silent takes stay silent. There is no normalization,
fade, resampling or audio duration limit. An incompatible audio codec needs a
separately approved adaptation rather than an automatic transcode.

The script validates before rendering and exits with a list of problems
when:
- segments don't tile `0 → end` contiguously in order
- `end` is longer than the take
- a clip is missing, or shorter than `offset + duration × speed`
- a chunk's word indices are out of range or overlap

Frame counts check picture length. Verify speech sync through actual playback
and listening, including the seams and any independent audio tail.

## edl.json

All paths are relative to the EDL file. `clip` is relative to `clips_dir`, or
to the EDL folder when `clips_dir` is omitted. `font` is a required approved
font file; `font_index` selects a face in a collection (default 0).
Missing or unreadable fonts stop rendering before video segments are built.
There is no system-font fallback. Verify glyph coverage and shaping for the
approved text; never transliterate, translate or change the script to fit a font.

The following EDL is a fictional layout example. Replace its media, timing,
font and copy with the current approved inputs.

```json
{
  "take": "s01_sh010_t01_v02.mp4",
  "clips_dir": "broll",
  "stt": "qa/stt_words.json",
  "end": 27.0,
  "take_focus_y": 0.3,
  "take_split_focus_y": 0.05,
  "font": "fonts/approved.ttf",
  "font_index": 0,
  "sources_label": "<approved complete source badge>",
  "channel_label": "<CHANNEL NAME>",
  "out": "s01_render_v01.mp4",
  "segments": [
    {"start": 0.0, "end": 3.9, "layout": "full_m"},
    {"start": 3.9, "end": 5.1, "layout": "full_b", "clip": "src_day.mp4", "offset": 0.0, "speed": 0.6},
    {"start": 5.1, "end": 9.3, "layout": "split", "clip": "src_highlights.mp4", "offset": 12.3, "crop_bottom_frac": 0.12},
    {"start": 9.3, "end": 10.4, "layout": "full_m"},
    {"start": 10.4, "end": 12.7, "layout": "card"},
    {"start": 12.7, "end": 25.4, "layout": "split", "clip": "src_event.mp4", "offset": 114.3, "focus_x": 0.7},
    {"start": 25.4, "end": 27.0, "layout": "full_mz"}
  ],
  "chunks": [[0, 2, "A STARTUP JUST"], [3, 4, "BUILT A"]]
}
```

| Segment field | Meaning |
|---|---|
| `offset` | In-point in the source clip (s) |
| `speed` | Playback rate (< 1 slows). The script reads `duration × speed` seconds of source. |
| `focus_x` | 0–1 horizontal anchor for the cover-crop |
| `crop_bottom_frac` | Fraction trimmed from the bottom before cropping (burned-in subtitle bands) |

Captions and badges render verbatim. Supply the approved case and language,
including any source-label prefix, in the EDL. For older EDLs, explicitly add
the desired prefix to `sources_label` and select the approved font before
rendering; no English prefix or uppercase conversion is applied automatically.

## Layouts

| Layout | Picture | Caption y |
|---|---|---|
| `split` | B-roll top 1080×960, presenter bottom 1080×960 | 960 (on the seam) |
| `full_m` | Presenter full frame | 1350 |
| `full_mz` | Presenter full frame, 12% punch-in (closers) | 1350 |
| `full_b` | B-roll full frame | 1350 |
| `card` | Presenter in a rounded frame on black ("and here's…") | 1500 |

A split-screen option uses `split` segments plus a `card` beat on the pivot
line. Match an actual supplied reference only after inspecting it. A remix opens on `full_m` for the hook, alternates `full_b` and `split`
every 1.5–3s on the capability beats, uses `card` on the pivot, and closes on
`full_mz`. In practice each B-roll cut is its own segment.

A square (1:1) take works for `split` and `card`. For `full_m` it gets
cover-cropped hard, so generate the take at 9:16 when the edit goes
full-screen on the presenter.

## Captions

- A cue starts at its first word. It ends at the next cue's start, or 0.45s
  after its last word when the gap is over 0.6s. Cues are clipped at a
  layout-class change so a caption never jumps position mid-display.
- Style: the explicitly selected font at 64 px,
  white on a 22 px-radius pill at rgba(10,10,12,0.69).
- Badges: the approved complete source label top-left and channel name top-right, 26 px on
  a frosted pill with a thin outline, at y=70.

## B-roll provenance and rights

`broll/PROVENANCE.md` records, per source file: URL, title, channel, download
date and tool, SHA-256, the in-points actually used, and the **usage basis**.
The usage basis is the license, press-kit terms, written permission, or "editorial
commentary; private review only — clear before publishing". Downloading from
an official channel does not by itself grant reuse rights. Before anything is
published, the user confirms the usage basis. Also note any "prototype /
subject to change" disclaimers from the source.

## Review

The project's required review surface is its HyperFrames Studio project,
synced after each take and render (see the
[production policy](../../../contracts/production-policy.md)); pre-Studio canvas projects
with `showcase.json` keep the `showcase-html` canvas. A quick side-by-side
`viewer.html` is an optional plain static page with a `.css` beside it, opened
from disk; it is a visual aid, not a gate, and needs no server.

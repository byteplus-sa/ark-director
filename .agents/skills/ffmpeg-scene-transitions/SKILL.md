---
name: ffmpeg-scene-transitions
description: >-
  Assemble video clips in sequence using FFmpeg. Plan hard cuts, requested
  crossfades or fades, and diagnose drift when combining scenes of mixed
  durations. Excludes single-clip edits and side-by-side comparisons.
---

# FFmpeg Scene Transitions

**Start with hard cuts and unchanged audio.** Preserve source masters and
independent picture and sound tails. Stream-copy compatible clips where
possible. Disclose the consequences and obtain explicit scope for audio
crossfades, fades, padding, trimming, mixing or resampling.

Picture and sound advance by their own stream durations. A small difference
in either direction can accumulate across joins. Measure the offsets before
selecting a repair. Keep the last words and independent tails unless the
approved plan explicitly changes them. Use a new output path for each edit.

## Step 1 — Preflight the clips

Check every input before assembling:

```bash
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,r_frame_rate,duration -of csv=p=0 clip.mp4
ffprobe -v error -select_streams a:0 -show_entries stream=codec_name,sample_rate,channels,duration -of csv=p=0 clip.mp4
```

Confirm:

- compatible streams for direct concatenation, or matching picture size,
  format, frame rate and time base for crossfades;
- each clip's **video duration** and **audio duration** (they may differ);
- audio presence, channel layout and sample rate. The examples assume
  compatible audio on each clip and approved re-encoding at 48 kHz. For
  silent sources omit audio branches. Resolve mixed sound/silence placement
  before the edit.

Record the video duration `D` of each clip (for the offset math) and note any
clip whose audio is shorter *or* longer than its video.

## Step 2 — Choose the transition plan

Decide per boundary:

- **Crossfade (dissolve)**: only when requested or approved. Example duration 0.3–1 s.
- **Hard cut**: no transition. Use where a cut reads better (e.g. a deliberate
  time/location jump), or per the user's direction.
- **Open/close fades**: only when requested or approved; no default fade.

Write the plan as an ordered list of boundaries with their transition type and
duration, e.g. `cut, 0.5s, 0.5s, 0.5s` for four boundaries.

## Step 3 — Compute xfade offsets

Use one cumulative calculation for both equal and mixed durations. At
each boundary subtract its overlap from the combined picture length so far
to get the next offset. A hard cut has zero overlap. Add the next clip's
duration to that offset. The final length is the sum of durations less all
overlaps. Verify that the overlaps fit both clips without consuming more
than a shared clip's length.

For five 30.041667 s clips with overlaps of 0.3, 0.5, 0.5 and 0.5 s, the
offsets round to 29.74, 59.28, 88.83 and 118.37 s. The expected duration
is 148.41 s. Use the measured values at frame precision.

For the mixed-duration example at the end, compute offsets like this.

```python
durations = [30.041667, 14.041667, 30.041667, 30.041667, 14.041667,
             12.041667, 14.041667, 12.041667, 30.041667, 30.041667,
             30.041667, 30.041667]
overlaps = [0.5] * (len(durations) - 1)
combined = durations[0]
offsets = []
for duration, overlap in zip(durations[1:], overlaps, strict=True):
    offset = combined - overlap
    offsets.append(round(offset, 6))
    combined = offset + duration
final_dur = round(combined, 6)
print('offsets:', offsets)
print('final_dur:', final_dur)
print('fade_out_st:', round(final_dur - 0.5, 6))
```

For the 12-clip mixed film above this yields offsets
`[29.541667, 43.083334, 72.625001, 102.166668, 115.708335, 127.250002,
140.791669, 152.333336, 181.875003, 211.41667, 240.958337]`, final duration
`271.000004`, fade-out start `270.500004`. These offsets apply only to the
12-clip example.

## Step 4 — Build the command

Example for explicitly approved crossfades, opening/closing fades and audio
padding to the selected picture spans, not a default finalization recipe.
Template for 5 clips (0=first … 4=last). Adjust the number of `-i` inputs, the
`xfade`/`acrossfade` links, and the offsets to your plan. The key details:

- `settb=AVTB` on every video branch prevents an `xfade` timebase mismatch.
- Only when the approved edit requires matching the picture duration `D`:
  `apad=whole_dur=<D>` when audio is shorter than video, `atrim=0:<D>` (plus
  `asetpts=N/SR/TB` to restart the timeline) when audio is longer than video.
- `afade`/`fade` handle the open and close.

```bash
D=30.041667   # per-clip VIDEO duration in seconds (from Step 1)

ffmpeg -y -v error \
 -i clip0.mp4 -i clip1.mp4 -i clip2.mp4 -i clip3.mp4 -i clip4.mp4 \
 -filter_complex "\
[0:v]fade=t=in:st=0:d=0.5,settb=AVTB[v0];\
[1:v]settb=AVTB[v1];[2:v]settb=AVTB[v2];[3:v]settb=AVTB[v3];[4:v]settb=AVTB[v4];\
[v0][v1]xfade=transition=fade:duration=0.3:offset=29.74[v01];\
[v01][v2]xfade=transition=fade:duration=0.5:offset=59.28[v02];\
[v02][v3]xfade=transition=fade:duration=0.5:offset=88.83[v03];\
[v03][v4]xfade=transition=fade:duration=0.5:offset=118.37[v04];\
[v04]fade=t=out:st=147.9:d=0.5[vout];\
[0:a]apad=whole_dur=$D,afade=t=in:st=0:d=0.5[a0];\
[1:a]apad=whole_dur=$D[a1];[2:a]apad=whole_dur=$D[a2];\
[3:a]apad=whole_dur=$D[a3];[4:a]apad=whole_dur=$D[a4];\
[a0][a1]acrossfade=d=0.3[a01];\
[a01][a2]acrossfade=d=0.5[a02];\
[a02][a3]acrossfade=d=0.5[a03];\
[a03][a4]acrossfade=d=0.5[a04];\
[a04]afade=t=out:st=147.9:d=0.5[aout]" \
 -map "[vout]" -map "[aout]" \
 -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p \
 -c:a aac -b:a 192k -ar 48000 -movflags +faststart \
 film_v01.mp4
```

Notes:

- The fade-out `st` = final_duration - fade_duration (148.41 - 0.5 ≈ 147.9).
- `apad=whole_dur` pads audio that is *shorter* than its video. Longer audio
  needs a separate trim decision; this example does not authorize tail loss.
- For a hard cut at a boundary, use `concat` (or `concat` the pair first) instead
  of `xfade` for that join — the `settb=AVTB` on the `concat` output keeps the
  timebase uniform for the following `xfade`.

## Step 5 — Verify the result

```bash
# Total duration and streams
ffprobe -v error -show_entries format=duration,size -of csv=p=0 film_v01.mp4
ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 film_v01.mp4
ffprobe -v error -select_streams a:0 -show_entries stream=duration -of csv=p=0 film_v01.mp4

# Full decode (any output = error)
ffmpeg -v error -i film_v01.mp4 -f null -
```

Pass criteria:

- video duration ≈ expected final duration (from Step 3);
- audio duration and offsets match the approved sound timeline; equal
  picture/audio duration alone does not prove sync;
- decode reports no errors.

**Boundary contact sheet (standard step).** A single xstack contact sheet with
one frame from the midpoint of every crossfade catches black frames, wrong
content at a seam, or a missing transition. Generate it at the same time as the
decode check:

```bash
# One frame at each crossfade midpoint. For each boundary i, sample at
# (offset_i + transition_duration/2). Adjust -ss values and xstack layout to
# the number of boundaries.
ffmpeg -y -v error \
 -ss 29.891667 -i film_v01.mp4 \
 -ss 59.533334 -i film_v01.mp4 \
 -ss 89.075001 -i film_v01.mp4 \
 -ss 118.616668 -i film_v01.mp4 \
 -filter_complex "[0:v][1:v][2:v][3:v]xstack=inputs=4:layout=0_0|w0_0|0_h0|w0_h0,scale=1920:-1[out]" \
 -map "[out]" -frames:v 1 boundaries_contact.png
```

Each strip should show the two neighboring scenes visibly mixing — never black,
never a hard jump. Also spot-check the opening, the ending, and any hard-cut
boundary. Watch and listen at full speed. Check distinct audible events against
the picture near the start and end of each segment, reporting unresolved
alignment where silence or repetition makes measurement inconclusive.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `xfade` fails: "main timebase … do not match" | mixed timebases (e.g. a `concat` output feeding `xfade`) | add `settb=AVTB` to every video branch |
| audio leads/lags video, worse in later scenes | per-clip audio and video spans differ | measure independent spans and offsets; obtain explicit approval for a scoped timing edit |
| audio drifts despite an authorized padding edit | longer audio or an offset may be involved | report the remaining mismatch; do not truncate automatically |
| jump/cut where a crossfade was wanted | wrong offset or a missing `xfade` link | recompute offsets from Step 3 (cumulative method for mixed durations) |
| audio resampled unexpectedly | clips have different sample rates | preserve masters and obtain approval for any required resampling |
| last scene audio ends early | fade-out `st` too large | set `st = final_duration - fade_duration` |

## Worked example — mixed durations, audio longer than video

A hypothetical explicitly approved trim-and-crossfade edit of a 12-clip film
of mixed durations (30.04s / 14.04s / 12.04s / 30.04s …) where
every clip's audio is slightly *longer* than its video. Offsets come from the
cumulative script in Step 3. The audio branches trim (`atrim`) instead of pad;
`asetpts=N/SR/TB` restarts each audio timeline so `acrossfade` sees clean
0-based streams.

```bash
D0=30.041667; D1=14.041667; D2=30.041667; D3=30.041667; D4=14.041667
D5=12.041667; D6=14.041667; D7=12.041667; D8=30.041667; D9=30.041667
D10=30.041667; D11=30.041667

ffmpeg -y -v error -stats \
 -i clip0.mp4 -i clip1.mp4 -i clip2.mp4 -i clip3.mp4 -i clip4.mp4 \
 -i clip5.mp4 -i clip6.mp4 -i clip7.mp4 -i clip8.mp4 -i clip9.mp4 \
 -i clip10.mp4 -i clip11.mp4 \
 -filter_complex "\
[0:v]settb=AVTB[v0];[1:v]settb=AVTB[v1];[2:v]settb=AVTB[v2];[3:v]settb=AVTB[v3];[4:v]settb=AVTB[v4];[5:v]settb=AVTB[v5];[6:v]settb=AVTB[v6];[7:v]settb=AVTB[v7];[8:v]settb=AVTB[v8];[9:v]settb=AVTB[v9];[10:v]settb=AVTB[v10];[11:v]settb=AVTB[v11];\
[v0][v1]xfade=transition=fade:duration=0.5:offset=29.541667[v01];\
[v01][v2]xfade=transition=fade:duration=0.5:offset=43.083334[v02];\
[v02][v3]xfade=transition=fade:duration=0.5:offset=72.625001[v03];\
[v03][v4]xfade=transition=fade:duration=0.5:offset=102.166668[v04];\
[v04][v5]xfade=transition=fade:duration=0.5:offset=115.708335[v05];\
[v05][v6]xfade=transition=fade:duration=0.5:offset=127.250002[v06];\
[v06][v7]xfade=transition=fade:duration=0.5:offset=140.791669[v07];\
[v07][v8]xfade=transition=fade:duration=0.5:offset=152.333336[v08];\
[v08][v9]xfade=transition=fade:duration=0.5:offset=181.875003[v09];\
[v09][v10]xfade=transition=fade:duration=0.5:offset=211.41667[v10f];\
[v10f][v11]xfade=transition=fade:duration=0.5:offset=240.958337[vout];\
[0:a]atrim=0:$D0,asetpts=N/SR/TB[a0];\
[1:a]atrim=0:$D1,asetpts=N/SR/TB[a1];\
[2:a]atrim=0:$D2,asetpts=N/SR/TB[a2];\
[3:a]atrim=0:$D3,asetpts=N/SR/TB[a3];\
[4:a]atrim=0:$D4,asetpts=N/SR/TB[a4];\
[5:a]atrim=0:$D5,asetpts=N/SR/TB[a5];\
[6:a]atrim=0:$D6,asetpts=N/SR/TB[a6];\
[7:a]atrim=0:$D7,asetpts=N/SR/TB[a7];\
[8:a]atrim=0:$D8,asetpts=N/SR/TB[a8];\
[9:a]atrim=0:$D9,asetpts=N/SR/TB[a9];\
[10:a]atrim=0:$D10,asetpts=N/SR/TB[a10];\
[11:a]atrim=0:$D11,asetpts=N/SR/TB[a11];\
[a0][a1]acrossfade=d=0.5[a01];\
[a01][a2]acrossfade=d=0.5[a02];\
[a02][a3]acrossfade=d=0.5[a03];\
[a03][a4]acrossfade=d=0.5[a04];\
[a04][a5]acrossfade=d=0.5[a05];\
[a05][a6]acrossfade=d=0.5[a06];\
[a06][a7]acrossfade=d=0.5[a07];\
[a07][a8]acrossfade=d=0.5[a08];\
[a08][a9]acrossfade=d=0.5[a09];\
[a09][a10]acrossfade=d=0.5[a10f];\
[a10f][a11]acrossfade=d=0.5[aout]" \
 -map "[vout]" -map "[aout]" \
 -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p \
 -c:a aac -b:a 192k -ar 48000 -movflags +faststart \
 film_v01.mp4
```

Expected picture duration is 271.000004 s before frame rounding. Verify
actual timings and sync with Step 5.

## Reference

- `ffmpeg` skill — general single-clip operations; this skill's crossfade
  recipe above is self-contained.

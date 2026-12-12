# Lyric timing and performance checks

## Timestamped lyric timeline (for performance videos with lip-sync)

When the performer must lip-sync the full verse and complete lyric coverage
is critical, **do NOT** group all lyrics into one or two large `{...}` blocks.
Instead, bind each lyric line to its own timestamped slot:

```
[2-4 seconds] { I counted every streetlight on the way, }
[5-7 seconds] { back when the nights were longer than the days. }
[7-8 seconds] { I don't recall the reasons, }
```

Add an explicit mandate:

```
The performer performs every line below in full, in order, at its timestamp.
No line may be skipped, shortened, mumbled, or reordered.
```

**When to use this technique:**
- Rap or fast-paced vocal delivery (high dropout risk)
- Any performance video where complete lyric coverage is a hard requirement
- When the audio reference has dense, continuous vocals with no long pauses

**When NOT needed:**
- Ballads with long pauses between lines
- Videos where the visual story matters more than lyric accuracy
- Native audio where the model has space to breathe

**How to get the timestamps (ASR-to-timeline procedure):**

1. Run speech recognition (ASR) on the audio master
2. Extract word-level `start_time_ms` and `end_time_ms` from the result
3. Group words into lyric lines at natural phrase boundaries (commas, periods,
   bar changes)
4. For each line, take the first word's start time and the last word's end
   time
5. Preserve the raw word/line timings as evidence without rounding. Check ASR
   against listening; uncertain words or boundaries remain marked uncertain.
6. If simpler prompt windows help, derive a separate display interval that contains
   the verified phrase (for example floor the start and ceil the end). Do not
   snap offbeat vocals to a grid or replace evidence with rounded timings.
7. Use verified exact intervals or the separately labeled simplified windows as
   `[X-Ys] { line }` slots. Untimed drafts may use ordered lyric cues; do not invent
   measured timings without the audio.

Example ASR-to-timeline conversion:

```
# ASR returns word-level timestamps:
"river" start=12340ms  "kept" start=12700ms  "our" start=12950ms
"secrets" start=13190ms  "till" start=13610ms  "the" start=13770ms
"morning" start=13890ms  "came" start=14400ms end=14910ms

# Verified phrase interval: 12.340–14.910s; retain as evidence.
# Separate simplified prompt window:
[12-15 seconds] { river kept our secrets till the morning came, }
```

## Post-generation lyric verification (for audio-first / native audio)

The caller verifies actual audio and visible performance after generation:

1. Inspect returned streams; extract audio when present (`ffmpeg -vn`). A
   requested silent output has no generated lyric track to transcribe.
2. Use ASR as a transcript aid and compare it against approved lyrics.
3. Listen to verify the words, delivery and musical continuity. ASR alone
   cannot certify these or lip-sync.
4. Review visible mouth timing against the intended master during every
   designated performance phrase, including the end.
5. If lyrics or timing fail, record the affected phrase and propose a scoped
   repair. Master muxing restores soundtrack fidelity only; a mouth mismatch
   needs timing repair or a reviewed retake within authorization.

This step is especially important for:
- Rap and fast vocal delivery
- Long verses
- Native audio generation

## Rap and fast vocal delivery

Dense delivery can make missing words or timing drift harder to notice. Review
the actual phrases; do not rank risk or prescribe repairs from genre alone.

Specific guidance for rap:
- Use per-line timing when complete timed coverage is requested and audio evidence
  exists; otherwise supply ordered lyric cues and mark timing unresolved
- Set the "no line may be skipped, shortened, mumbled, or reordered" mandate
- Compare ASR with listening and visual mouth timing to verify coverage
- Split a verse only when its measured duration, performance or a reviewed
  failure calls for separate clips; preserve an approved continuous take
- Include a delivery cue: "jaw opening fully on vowels, lips stay in frame
  throughout"

# Video-to-Video Inputs

This contract covers identity references, source footage and audio preservation
for the motion-recast, object-swap, restyle, VFX-edit and execution modes of
`seed-genjutsu`.

Restyle and motion transfer use default-on
[visual preparation](../skills/seed-genjutsu/references/visual-reference.md):
actual full source frame plus optional selected refs, then original video plus
those refs and a selected generated still. No supplied image is not opt-out.
Explicit off/words-only/no-image-generation wins; default-on is not permission.
Frame-only image synthesis and complete downstream counts/roles need current
support before dependent assets. Character swaps keep their identity-first
recipe. All stages preserve the original source and audio.

Use supplied references of real people directly in supported roles without asking about account access. An explicitly selected reusable library asset must be active, accessible to the project and accepted for the intended reference role. Use an ordered reference label in the prompt and keep transport identifiers in the request.

## Template Factory Direct Uploads

Template Factory uses the selected source directly. Before creating dependent assets, check the full input combination, including media types, roles, counts, formats and durations. Keep an unsupported combination pending and preserve any use limits specified in the brief.

## Source footage

- **Inspection.** Record duration, frame rate, aspect ratio, resolution, audio
  streams, cut times and SHA-256 before writing a prompt.
- **Length.** Check the selected model and route's current documented input
  limits. Preserve the source timeline; propose splitting only when current
  limits or inspected content warrant it, with user approval of the spans.
- **Trim by route.** Keep the original unchanged. Verify current duration
  increments and frame-count constraints before preprocessing either route.
  Never impose an empirical 8n+1 pattern, whole-second rounding or a prior
  run's duration tolerance. If a verified requirement needs trimming, padding
  or retiming, explain alternatives and timing/audio consequences, then obtain
  user approval for that specific adaptation before proceeding.
  - *Reference routes* use currently supported duration settings without
    silently rounding the source.
  - *Edit routes* preserve the selected source timeline; frame-count patterns
    do not guarantee exact output timing.
  - An approved trim is a separate, frame-exact derivative. Record its source
    span, command and hashes; keep picture and sound tied to their approved
    spans. With no approved trim, use the full source.

  Example only for an approved trim:
  ```bash
  ffmpeg -ss <approved-start> -i <source>.mp4 -t <approved-duration> -map 0:v:0 -map 0:a:0? \
    -c:v libx264 -crf 16 -preset slow -c:a pcm_s24le source/<stem>_trim.mov
  ```

- **Derivatives.** The original source hash stays the identity of the take: its
  subject map binds to it. Any approved picture or audio
  derivatives are recorded against that hash, with
  their own SHA-256 and the command that produced them.

## Audio preservation

Preserve the source with its audio; no muted-input, extraction or mux step is
required. Native generated audio is sufficient unchanged when it meets the
brief. Use current capability evidence for the exact model, operation and
transport to select supported source-audio handling and `generate_audio`;
an output-audio flag does not establish source-input requirements or guarantee
sample-exact preservation.

Do not assume native support when it is unknown. An unsupported source or
requested sound route stays unresolved; explain alternatives and obtain
explicit approval before preparing an adaptation. Do not silently mute the
source, disable native sound or create a post bed.

An exact supplied master or explicitly preserved source soundtrack stays
unchanged. Verify actual output against that requirement. If transport muxing
is needed, prefer compatible stream-copy and preserve independent tails and
offsets. A codec mismatch needs a disclosed, approved transcode, not automatic
normalization, padding or truncation.

## Requested audio changes

Use these routes only when the user requests or approves the sound change.
Finalization and a visual edit alone do not select them.

| Route | Use when | Method |
| --- | --- | --- |
| **Original** | Exact source sound is explicitly required | Preserve it directly where supported; use compatible stream-copy muxing only if needed |
| **New** | The brief asks for new music, SFX, ambience or voice | Generate with Seed Audio or use an approved library track within the selected scope |
| **Mixed** | Keep one layer (usually dialogue) and replace the rest | Separate the saved audio with the VOD voice/background tool, mix the kept stem with the new stem |
| **Re-voiced** | New words or a new voice over the same picture | Post voice overlay through `audio-dubbing`; lip-sync work follows the [audio-video alignment contract](audio-video-alignment.md) and is opt-in |

Measure picture and audio timing before an authorized mux. Do not use padding
or `-shortest` to hide a mismatch. For compatible streams, this optional
transport recipe copies both streams without an audio filter:

```bash
ffmpeg -i <generated>.mp4 -i <audio>.m4a -map 0:v:0 -map 1:a:0 \
  -c copy <derivative>.mp4
```

- Keep the generated master. Any muxed file is a derivative with its own
  SHA-256 and a recorded recipe.
- Measure decoded frame timestamps, duration, playback speed and cut boundaries
  against the approved source span for both routes. Report mismatches; no
  frame-count recipe or blanket tolerance establishes a pass. Obtain user
  approval before any corrective trim, padding or retiming, and record the
  derivative and its audio consequences.
- Output frame rate may differ from the source. Audio aligns by time; check two
  or three sync points (hits, claps, plosives) by playback.
- When a person speaks on screen, the mouth follows the source mouth motion.
  Check plosives and open vowels. Report visible drift and obtain a scoped
  repair or retake decision; it is never accepted or repaired silently.

## Provider rejections

Report the provider’s error, affected input and request ID when available. Stop the rejected submission and preserve the input. Do not alter media or switch providers to bypass the decision.

Only when the provider reports that the account lacks access to real-person inputs, ask the user to enable BytePlus Advanced Creation Rights (ACR) on ModelArk, or complete [Lumina KYC](https://docs.byteplus.com/en/docs/seedream/lumina-kyc-verification) if they used Lumina CLI. For other errors, address the reported cause.

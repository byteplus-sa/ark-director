# Seed Audio 1.5 Destination Capability Rules

**Keep prompt craft platform-neutral.** ModelArk, Lumina, Dreamina and other
destinations may expose different operations, reference syntax, limits and
export settings for a model. This bundle selects none of them and does not
establish that Seed Audio 1.5 is available through any particular interface.
Preserve the selected platform and model; never infer one from prompt language,
an example token or a product link. This skill writes text, not API requests.

## Resolve destination requirements

Use current evidence supplied by the caller for the exact platform, model,
operation and interface. The caller verifies official documentation, tool
schemas and account access before separately authorized execution.

- Verify supported input combinations, reference roles and syntax, duration,
  prompt length, asset counts/formats/sizes, output tracks and export controls.
- ModelArk API fields are not UI tags; Lumina or Dreamina UI/app conventions
  are not automatically ModelArk fields or interchangeable CLI parameters.
- With no selected destination or verified limits, preserve the creative brief
  and supplied reference labels. Continue a portable text draft without
  credentials, API discovery or a platform-selection question unless the
  requested deliverable needs destination-specific syntax or feasibility.
- Unknown support is not verified support or a reason to drop a requirement.
  A verified conflict needs a scoped proposal and confirmation before changing
  duration, assets, track groups, wording, platform or model.
- A prompt does not upload an asset, grant access, perform separation or
  guarantee exact synchronization or a particular returned file.

## Evidence and status

Original material compiled: 2026-10-10; stem-separation and prompting strategies
updated: 2026-11-04. The supplied bundle labels its source edition "1.5".
That is provenance, not a platform profile or current-user selection.
Private source URLs are omitted from this repository adaptation. The source
titles and compilation dates below describe the supplied bundle's provenance;
they do not imply independent source access or verification during installation.
Public links are retained as references, not as verified availability evidence.

- Best practices for audio-track separation prompts (supplied private source), read on 2026-11-04, document PE version 5.0: source-mix separation, positive targets, exact quote anchors, grouped tracks, singing ownership, and acoustic effect descriptions. The PE version does not rename this model-adapter edition.

- New product demonstrations, complex timelines, and track examples (supplied private source): primary basis for sound-control writing and demonstrated capabilities.
- User-provided new requirements document (supplied private source): provisional basis for input combinations, length, and extraction output counts. Requirements material is not a formal API guarantee.
- [Official Dreamina SeedAudio 1.5 introduction](https://dreamina.capcut.com/ai-model/seedaudio-1-5): supplementary product descriptions of audio references, video accompaniment, complex timing, and tracks; not evidence for formal API fields or launch status.

The Dreamina link is a platform-specific source, not the default destination or
authority for other services. Neither old Seed Audio 1.0 API limits nor the
historical 1.5 planning values below are universal Seed Audio 1.5 constraints.

## Creative intents usable in optimization

- Natural-language joint creation of voices, music, ambience, and effects.
- Audio references for character timbre and expression: specify character, asset, and desired reference attributes. Users may request timbre, accent, emotion, style, or rhythm references, without a guarantee that arbitrary attributes are fully isolated.
- Video references for dubbing, scoring, and effects, optionally together with voice-reference audio. Let the model use the assets; this skill does not observe them or invent shots/actions.
- Complex time intervals to organize dialogue, music, ambience, and action effects, including meaningful concurrent sounds. Actual adherence has not been tested in this project.
- Specified sound extraction/separation from input source audio. Demonstrations include character vocals, music, ambience, and particular effects; precise source separation is not guaranteed.

These are prompt-writing intents, not an all-platform feature matrix.
**Track scope:** Support prompt writing for separation/extraction from an original mix: characters, all voices, instrumental music, music including singing, ambience/specific effects, or requested combinations. Organize source, track count, and positive target per track; identify complex speakers through supplied exact lines, not visual positions or invented timbres. See guide section 13. A request only for a well-layered mix remains about prominence; do not turn it into a separation task.

The practice document describes an audio-understanding/prompt-enhancement/extraction pipeline. This optimizer writes text only; it does not listen blind, detect speakers, extract audio, or claim completed track files. The document does not establish a single new-generation call simultaneously returning a mix and all independent tracks. For that explicit requirement, explain the host-workflow uncertainty and give a pending proposal rather than silently returning only a mix.

## Historical planning snapshot

**Not universal limits.** These supplied values are not independently verified.
Use them only if the caller explicitly selects this provisional planning
profile; otherwise apply verified destination limits or leave them unknown.

| Item | Supplied source snapshot | Portable handling |
| --- | --- | --- |
| Generation duration | 6 minutes, or 360 seconds | Not a default length or universal ceiling; verify the selected operation. |
| Prompt | At most 10000 characters, with possible truncation described | Verify the destination's length measurement and limit; never rely on truncation. |
| Audio references | Up to 6; a 6-minute reference-length capability was described | Reference length is separate from output duration; verify per-asset and aggregate limits. |
| Video references | Up to 1, together with audio references | Verify the complete input combination; preserve tags and sound responsibilities. |
| Image references | Up to 1, not simultaneous with audio/video inputs | A source-profile restriction, not an all-platform rule; do not add images proactively. |
| Source-audio extraction outputs | One or multiple tracks, up to 6 | Verify extraction and track-count support; never silently combine requested targets. |
| Asset formats/sizes and reference fields | No complete formal API rules established by this bundle | Do not inherit parameters or invent values; ordinary writing may continue. |

Keep these values out of runtime defaults and ordinary prompt boilerplate.
Before generation, the caller independently verifies the selected destination's
limits and account access, even when the provisional profile was used to plan.
Final prompts may contain requested creative duration, not capability claims.

## Timing feasibility check

Check total duration and interval endpoints against the user's timing and any
verified destination maximum (or an explicitly selected provisional planning
profile). Without a known maximum, do not enforce 360 seconds or another
service's ceiling. Check line capacity, pace, pauses, serial actions and silence
independently. Do not default unspecified duration to 6 minutes. Clarify only
real capacity conflicts; being below a service maximum does not prove feasibility.

## Reference principles

Preserve supplied reference tokens and mappings by default, including
`{{Audio 1}}`, `@Audio2` and `@音频1`. Adapt control syntax only when the selected
destination's accepted syntax and binding are verified. Do not renumber by
appearance order or translate tags merely because prose uses another language.
Use `Audio 1` as a neutral descriptive label for one known unnumbered audio
asset; it is not an upload ID or guaranteed parser token. Clarify multiple
unnumbered assets only when their relationships are unclear. Never replace
literal tags inside speech or extraction quote anchors. Apply the same
preservation rule to video references; invent no standardized video tag.

A timbre reference and source audio for extraction have different responsibilities. Preserve existing mappings; ask first when multiple assets and characters cannot be paired. A prompt does not substitute for actually supplying assets.

## Timeline form

The sources' `[start s:end s]` notation, e.g. `[6.3s:10.5s]`, is a writing
convention, not a universal API format. Preserve supplied timing syntax unless
the selected destination requires a verified adaptation. State an established
total duration at the start. Continuous music/ambience may span multiple lines.
Put intervals beside their sound objects; define roles in advance if useful.

Literal Chinese prompt example:

> 总时长 12 秒。阿宁的声音清亮，表达从迟疑转为坚定。
> [0.0s:12.0s] 轻柔钢琴在背景铺底，对白时保持较轻，最后两秒渐弱。
> [2.0s:5.0s] 阿宁说：“我会回来。”
> [4.5s:6.0s] 在台词末尾响起轻微衣料声，随后脚步渐远。

This example is not a universal default. Use time labels only when users supplied the corresponding time points/intervals or explicitly authorized timeline design. Total duration does not authorize segmentation. With total duration only, use natural-language total duration and event order, adding neither segment nor whole-piece labels. Local timing does not authorize filling other segments; relative pauses do not become calculated absolute intervals. Endpoints must not exceed an explicit total duration or an applicable verified destination limit. Preserve purposeful cross-layer overlap; resolve unreasonable simultaneous repeated speech by the same character. Interval start must precede end. Clarify conflicting user values rather than changing times yourself.

Special separators in isolated source examples have not been confirmed as mandatory syntax. Timestamps are creative control, not guarantees of frame/sample precision or fixed timing tolerance.

## Stem-separation / extraction form

The following examples assume the source label was supplied. Preserve another
label when used by the caller; these examples do not impose a tag syntax.

“Extract three tracks from @音频1: ① all voices; ② background music; ③ all effects.” Use the input-appropriate language.

“Extract two voice tracks from @音频1: ① all vocal content of the speaker who said ‘Oh, yes. I like that’; ② all vocal content of other speakers.” Preserve the quote exactly, including punctuation; do not perform it again.

“Separate the original mix into three tracks: ① male spoken dialogue; ② the old lady's voice; ③ background music including male singing.” Preserve requested singing inclusion, grouped speakers, combined music/effects, and conditional BGM; do not force one track per character or a universal three-way split.

Use only supplied sources and audible traits, not clothing, color, screen position, or invented timbre. Missing crucial identification or an unclear retained target in a removal-only request requires a concrete clarification and pending draft. Keep explicit exclusions brief; define positive targets first without adding unrelated negative-source lists.

Preserve original content, order, and performance. Do not edit lines/quote anchors, redub, stylize, add new effects, or prepend a generation-specification header. Output an optimized extraction prompt only. The practice document does not establish a universal track-count ceiling; use verified destination limits, not the historical snapshot by default.

## Audio reference with bare dialogue

When one known timbre reference is bound to input dialogue, use its supplied
label plus current-line performance and original line. For a supplied
`@Audio2`, write "Speaker (@Audio2) says sincerely at a natural pace: 'original
line'." Do not infer age, gender, identity, personality, or voice characteristics
from text, or claim audio analysis. Invent no reference without existence
information. See the shared sound guide for details. Examples do not authorize
translating input-language output.

## Quality cues and user-supplied delivery conditions

Use an optional brief-led style opening, not a default technical header.
The source bundle's approximately 40.00 kHz stereo suggestion is not a portable
quality setting and must not be inserted unless the user requests it.
Preserve supplied sample rate, channels, encoding and aesthetic requirements.
Actual file properties depend on verified generation/export settings and
inspection, not natural-language prompting. Ordinary creative bodies need no
configuration explanation. Extraction must not remake source audio for quality.
Clarify verified unsupported requirements when alternatives are unacceptable;
unknown configuration does not justify deleting a requirement or claiming it
will be met. Generation, extraction and independent-track delivery each require
their own destination-specific support.

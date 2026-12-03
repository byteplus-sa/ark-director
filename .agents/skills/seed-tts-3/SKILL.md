---
name: seed-tts-3
description: Write and refine Seed TTS 3.0 speech prompts. Use for expressive narration, inline tags, pronunciation, multilingual speech, and dialogue. Do not use for API setup or voice-training operations.
---

# Seed TTS 3.0

**Author the words to be spoken and their delivery.** Keep this skill focused
on prompting, expressive narration, pronunciation, multilingual speech, and
dialogue planning. Do not make API calls, read credentials, generate audio, or
train voices as part of this skill.

## Use the References

- Read [Tags](references/tags.md) before inserting or validating inline controls.
- Read [Languages](references/languages.md) for coverage or regional variants.
- Read [Expressive Speech](references/expressive-speech.md) for naturalness,
  pronunciation, Tagalog, Taglish, and listening-based refinement.
- Read [Multilingual and Dialogue Patterns](references/multilingual-dialogue.md)
  for longer multilingual speech, changing languages, or multiple speakers.

Resolve paths relative to this skill directory. The bundled references work
offline. Do not load or require another skill.

## Understand the Brief

Identify the audience, intended language, purpose, delivery, and speakers from
the user's brief. Ask a focused question when a missing choice materially
changes the result; otherwise choose a modest delivery and state the assumption.

Distinguish a new script, an authorized rewrite, a tags-only revision, and a
usage question. **Preserve supplied wording, names, numbers, punctuation, and
meaning** unless rewriting, translation, or pronunciation respelling was
requested. A tags-only revision changes only the delivery controls.

If supplied text is empty or a required dialogue turn is missing, ask for the
missing speech rather than inventing it. For a new-script request, use the
brief to write the content. Answer usage questions directly without producing
an unrelated script.

## Write Speech, Not Instructions

Treat the prompt as **literal speech text**, not a chat prompt. Keep directions
such as "read this happily", stage directions, speaker names, language labels,
and production notes outside the spoken block.

Distinguish intended controls from **literal bracketed speech** in supplied
copy. For example, the user may want to speak the label in The label says
`[happy]`. Catalogue membership is not permission to remove it or reinterpret
it as a delivery cue. When literal escape syntax is unverified, explain the
conflict and ask for approval of a spelled-out spoken rendering. Do not invent
escaping, silently strip brackets, or substitute a vocalization. Keep an
unresolved literal-versus-control conflict out of ready-to-synthesize
**Speech Text**; return a focused clarification instead.

Use natural punctuation to shape phrases. When rewriting is permitted, prefer
short conversational sentences, contractions, questions, and vocabulary suited
to the audience. Preserve legal wording, numbers, and approved copy when exact
reading matters. Punctuation can influence cadence but does not specify exact
pause durations.

## Plan Delivery

Use exact lowercase spellings and brackets from the **82-tag catalogue**:

| Control Type | Effect | Example |
| --- | --- | --- |
| Emotion | Tone of following speech | `[reassuring]Everything is okay.` |
| Paralanguage | Vocalization at its position | `[gasps][surprised]You planned all of this?` |
| Voice Attribute | Delivery of following speech | `[soft]Let's take our time.` |

For expressive or less robotic delivery, place compatible controls before
**every sentence**, including sentences inside one language segment or speaker
turn. Check Japanese and Korean sentences as well as Latin-script punctuation;
a line break or language change is not a verified reset.

Choose a deliberate emotion or delivery cue that fits the sentence. A small
number of compatible cues is a useful authoring heuristic, not a model limit.
Avoid contradictory controls such as `[quiet][very loud]`. Add nonverbal cues
only where their audible vocalization makes sense; do not fill every sentence
with laughter, breaths, or gasps.

Distinguish `[laughing]` from `[laughs]`, `[crying]` from `[cries]`, and
`[panting]` from `[pants]`. These have different control categories.
Flag unknown tags. If replacing one, explain that the documented alternative
is not necessarily an exact equivalent.

Do not invent inline speaker-switch, language, reset, timing, SSML, or phoneme
controls. This tag catalogue does not verify those syntaxes; it does not rule
out separately documented features in a chosen interface. `[choked up]` is
unverified because it is absent from the catalogue. Tag precedence, exact
scope duration, and consistent results across every voice are not established.

## Handle Pronunciation

For acronyms pronounced as individual letters (**initialisms**), prefer ASCII
hyphens: `AI` becomes `A-I`, `LLM` becomes `L-L-M`, `GPU` becomes `G-P-U`, and
`API` becomes `A-P-I`. Keep acronyms spoken as words, such as `NASA`, unchanged.
Do not split every uppercase name, unit, identifier, or letter-number code.

Explain any pronunciation respelling of supplied text and preserve other
wording. Do not change letters or punctuation in a tags-only revision without
approval. Ask how a name or ambiguous acronym should sound when it matters.
Keep readable display copy separate from pronunciation-oriented speech text.

This is an authoring heuristic, not a pronunciation guarantee. Hyphens are
literal punctuation, not phoneme controls. Recommend a listening check with
the selected voice before committing to a longer recording.

## Write Multilingual Speech

Write each segment in its intended language and preserve intentional
code-switching. Do not translate unless requested. The explanatory response
may be English while the speech remains in the user's requested language.

For mixed-language speech, leave a single forced language selection unset by
default when the chosen interface supports it. The correct interface setting
is outside this prompting guide; do not invent parameter values or syntax.
Keep the language of reference audio separate from the intended speech language.

**Pure Tagalog** stays in Tagalog. **Taglish** preserves deliberate
Tagalog-English mixing. English words intentionally used as documented controls
are delivery tags, not English speech to insert. Apply the literal-bracket
clarification rule when those words are intended as spoken copy.

Use the **101-entry language catalogue** as a coverage snapshot, not a promise
of voice availability, flawless pronunciation, or a regional accent. Generic
Spanish or Portuguese does not establish Mexican, Spanish, Brazilian, or
Portuguese regional delivery. State undocumented coverage or accent uncertainty
instead of silently substituting another language or variety.

## Plan Voices and Dialogue

Describe the desired voice in practical terms: timbre, energy, pace, audience,
and emotional range. Preserve a user-selected voice. Reuse the same voice for
the same person across language changes and episodes; do not prescribe new
cloning simply because the wording or language changes.

Use a distinct, stable speaker assignment for each person. Keep speaker labels
as headings outside each spoken block. Write complete, nonempty turns and tag
every sentence; language changes do not change the character's identity.
Do not imply that labels or tags switch voices automatically.

For several dialogue episodes, label each episode and preserve the cast and
turn order. Pauses, interruptions, overlap, and exact timing belong in separate
production notes, not invented inline controls.

Real-person voice references require **authorization**. Do not fabricate
reference audio, claim clone fidelity, or recommend automatic retraining.
Voice selection and reference delivery can influence cadence; prompting alone
does not guarantee a match.

## Return a Usable Result

For an authoring request, return **Speech Text** in one complete `text` code
block per speaker turn or standalone passage. Each block contains only spoken
words and intended inline tags. Put voice, language, and production notes
outside it; do not return API payloads or script schemas.

Add a short **Delivery Notes** section only when useful. Explain material
assumptions, approved wording changes, language choices, unknown controls, or
pronunciation uncertainty. For a tags-only request, preserve all original
words and punctuation.

Check tag spelling, placement, compatible cues, sentence boundaries, language
order, and label separation. A prompt review is not an audio test. State that
pronunciation, accent, naturalness, timing, and perceived identity need
**listening review** when audio has not been evaluated.

## Examples

**Warm welcome**

```text
[happy]Welcome back. [reassuring][soft]Let's take this one step at a time.
```

**Surprise with a vocalization**

```text
[curious]What is behind that door? [gasps][surprised]You planned all of this?
```

**English-Spanish speech**

```text
[happy]Hola, bienvenido. [reassuring]Welcome. [happy]We are glad you are here.
```

**Pure Tagalog**

```text
[happy][excited]Magandang umaga! [reassuring][soft]Huminga muna nang malalim bago tayo magsimula.
```

**Taglish**

```text
[excited][happy]May good news ako! [surprised][chuckles]I got the job, hindi pa rin ako makapaniwala!
```

These illustrate authoring and tag placement, not audio-verified results.

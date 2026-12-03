# Expressive Speech and Conversational Dialogue

## Sentence-Level Controls

For expressive speech, or when the user requests less robotic delivery, place
documented tags before every sentence. A single initial tag is not a precise
sentence-level delivery plan. Do not assume a line break, language change, or
speaker turn resets tag effects.

Check sentence boundaries inside each segment: Japanese may contain several
sentences without spaces, and Korean greetings may be followed by another
sentence. Check Latin punctuation and `。`, `！`, and `？`; do not treat every
abbreviation or decimal point as a sentence boundary.

Choose compatible cues for the meaning, such as an emotion plus a delivery
attribute. Add `[chuckles]`, `[laughs]`, `[gasps]`, or breath cues only where their
vocalizations make sense. More tags are not automatically more natural.
Avoid contradictory cues, invented resets, exact scope claims, and unsupported
precedence rules. There is no verified maximum or required tag count.

For a tags-only revision, preserve all wording, punctuation, and language order.
For a rewrite, use short conversational phrases, questions, contractions, and
natural code-switching only when rewriting is authorized.

```text
[happy][confident]Hello, this is the same voice. [reassuring][soft]Let's take our time.
```

```text
[happy][soft]こんにちは。[confident][soft]今は日本語で話しています。
[happy][soft]안녕하세요. [confident][soft]이제 한국어로 말하고 있어요.
```

## Acronyms and Initialisms

For acronyms intended as individual spoken letters (initialisms), prefer ASCII
hyphens between letters in the speech text: `AI` becomes `A-I`, `LLM` becomes
`L-L-M`, `GPU` becomes `G-P-U`, and `API` becomes `A-P-I`.
Keep acronyms spoken as words, such as `NASA`, unchanged. Do not blindly
hyphenate uppercase names, units, identifiers, or mixed letter-number codes.

Preserve other wording and explain respelling when revising supplied speech.
Do not change letters or punctuation in a tags-only revision without approval.
Keep readable titles or display text separate from pronunciation-oriented
speech text when necessary.

```text
[happy]Welcome to A-I Basics. [confident]We will explore L-L-M training and G-P-U computing.
```

This is an authoring heuristic, not a pronunciation guarantee. Hyphens are
literal punctuation, not a verified phoneme or SSML control. Audition the
wording with the selected voice before using it in a longer recording.
If pronunciation remains unclear, compare alternative spellings with the same
voice and otherwise unchanged text during an authorized listening review.
Keep the pronunciation decision separate from display copy and preserve other
wording when making the approved revision.

## Pure Tagalog and Taglish

For pure Tagalog, keep the speech in Tagalog; do not add English code-switching.
English names inside documented control brackets are delivery controls, not
English speech to insert into the script.

```text
[happy][excited]Magandang umaga! [reassuring][soft]Huminga muna nang malalim bago tayo magsimula.
```

For Taglish, preserve intentional Tagalog-English code-switching within and
between sentences; do not translate the script into a single language.

```text
[excited][happy]May good news ako! [surprised][chuckles]I got the job, hindi pa rin ako makapaniwala!
```

Leave a forced language selection unset by default for mixed speech when the
chosen interface supports it. Pure Tagalog should not be forced into English.
The catalogue lists Filipino as `fil`; this is a coverage label, not a
guarantee of pronunciation or a regional accent. This prompting reference does
not define interface settings.

Keep one speaker's identity stable throughout a multilingual passage.
A script or language change does not by itself justify replacing the voice.

## Two-Speaker Conversation

Use two distinct, stable voice assignments. Tag every sentence within each
turn and keep speaker labels outside spoken blocks. These are presentation
headings, not voice-switch commands.

**Speaker A**

```text
[curious][happy]Uy, may good news ka ba? [chuckles][curious]Bakit ang laki ng smile mo?
```

**Speaker B**

```text
[excited][happy]I got the job! [surprised][soft]Hindi pa rin ako makapaniwala.
```

**Speaker A**

```text
[happy][excited]I'm so proud of you! [reassuring][soft]Deserve mo talaga.
```

**Speaker B**

```text
[happy][chuckles]Thank you! [excited][confident]Tara, dinner tayo, my treat!
```

Keep intentional code-switching within each turn. For pure Tagalog dialogue,
keep every turn in Tagalog. State brisk or reflective conversational pacing in
production notes; inline tags do not establish exact gaps or overlapping speech.

## Refine and Deliver

If speech feels robotic, inspect wording, cue placement, pronunciation, and
generated pauses through listening review. The cloned reference's delivery may
influence cadence; tags are not a guaranteed fix. Consider a suitable expressive
reference only with authorization for its use. Do not
automatically retrain, replace a ready voice, or promise reference fidelity.

For comparisons, keep wording and voice selection fixed when changing tags.
Ask a listener to check pronunciation, emotional fit, pace, unnecessary
vocalizations, language transitions, and perceived voice continuity. Change
one aspect at a time so the reason for an improvement remains clear.

Present a complete passage or turn in one wrapped code block, with speaker
labels and delivery notes outside it. If an existing authorized audio example
is supplied, keep it paired with the exact text it represents. Do not claim
that a written tag worked without listening evidence.

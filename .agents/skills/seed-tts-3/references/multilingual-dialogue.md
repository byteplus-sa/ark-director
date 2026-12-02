# Multilingual Speech and Dialogue Patterns

## Choose a Pattern

**Keep each person's voice identity stable.** Language changes do not imply
speaker changes. Separate speaker labels, language notes, and production
directions from actual speech text.

| Pattern | Authoring Approach |
| --- | --- |
| One person, several languages | One continuous passage with sentence-level cues |
| One person, separate language passages | Label passages outside the speech and preserve the same voice |
| Two people, one language | Distinct speakers with complete alternating turns |
| Two people, fixed different languages | Keep each person's language and voice consistent |
| Speakers changing languages | Preserve speaker identity and the intended language order |
| Several dialogue episodes | Label episodes and keep the cast consistent |
| Three or more speakers | Identify each person outside spoken blocks and check turn order |

Do not invent speaker-switch controls or imply that a written cast list creates
native multi-speaker synthesis. This reference covers speech authoring, not
generation or assembly.

## One Voice, Nine Languages

The passage moves through English, Spanish, Japanese, French, German, Chinese,
Portuguese, Korean, and Indonesian. Each sentence has its own cues, including
the three Japanese and two Korean sentences.

```text
[happy][confident]Hello, this is one voice speaking several languages.
[excited][soft]Hola, ahora hablo español con la misma voz.
[happy][soft]こんにちは。[confident][soft]今は日本語で話しています。[happy][chuckles]声は同じです。
[happy][soft]Bonjour, je parle maintenant français avec la même voix.
[confident][happy]Hallo, jetzt spreche ich Deutsch mit derselben Stimme.
[happy][soft]你好，现在我用同一个声音说中文。
[excited][chuckles]Olá, agora estou falando português com a mesma voz.
[happy][soft]안녕하세요. [confident][soft]이제 같은 목소리로 한국어를 말하고 있어요.
[happy][confident]Halo, sekarang saya berbicara bahasa Indonesia dengan suara yang sama.
```

Use the same selected voice throughout. For mixed speech, leave a forced
language selection unset when the chosen interface supports it. Line breaks
and punctuation shape phrasing but do not promise exact pauses.
This is an authoring example, not evidence of flawless code-switching.

## One Voice, Separate Language Passages

Use separate passages when the user needs individually reviewable language
versions. Put the language heading outside each speech block. Preserve the
same voice and intended meaning; translation is allowed only when requested.
Do not describe separate passages as demonstrated continuous code-switching.

## Two Voices, Fixed Languages

Give each person a distinct, stable voice. This example keeps Speaker A in
English and Speaker B in Spanish.

**Speaker A, English**

```text
[curious]Where should we go first?
```

**Speaker B, Spanish**

```text
[happy]Podemos empezar por Madrid.
```

For a single-language conversation, keep both people's speech in that language
while retaining distinct voice assignments. The headings are presentation
labels, not words to be spoken or commands that switch voices.

## Two Voices, Language Changes Every Exchange

Keep each person's voice fixed while changing each turn's speech language.
The sequence below alternates speakers and uses English, Spanish, Japanese,
and French.

**Speaker A, English**

```text
[happy]Where should we travel first?
```

**Speaker B, Spanish**

```text
[happy]Podemos empezar por Madrid.
```

**Speaker A, Japanese**

```text
[happy]次は東京に行きましょう。
```

**Speaker B, French**

```text
[happy]Ensuite, allons à Paris.
```

Extend the pattern to additional languages only when requested. Check each
turn's language and speaker rather than treating the passage as one forced
language. Do not claim that speaker identity will sound identical across
languages without a listening review.

## Multiple Dialogue Episodes

Keep each episode under its own heading. Reuse the cast and voice preferences,
but adapt the delivery cues to each episode's meaning. Check that each episode
contains all intended turns and that no speech was accidentally moved or omitted.
Do not prescribe new cloning to reuse a character.

## Three or More Speakers

Give each person a distinct presentation label and stable voice preference.
Use one complete spoken block for each turn, including consecutive turns from
the same person when the brief calls for them. Check the intended cast size,
turn order, language changes, and missing or empty turns.

Keep interruptions, overlap, and timing targets in production notes. These
are not documented inline speaker or timing controls.

## Review the Speech

Check exact tag spelling, cues before every expressive sentence, language
order, stable speaker labels, and preserved wording. Do not insert language
labels into speech or translate supplied text without approval.

These examples are written patterns, not generated or audio-verified results.
Listening review remains necessary for pronunciation, language transitions,
cadence, emotional fit, and perceived identity.

**Workspace override:** Read [workspace rules](workspace-overlay.md) first. The renderer stays at 0.8.141; newer features need verification. Privacy, native-audio preservation, brief-led choices and the existing production owner override conflicting upstream recipes.

# Sound

Plan sound intentionally within the brief. Native or supplied audio may remain
unchanged, and purposeful silence is valid. Read [workspace rules](workspace-overlay.md)
before the optional upstream mixing recipes below.

## 1. The default

- **A film of any duration** keeps its approved sound. Add a music bed or effects only when explicitly requested or approved; duration alone never authorizes processing or a replacement soundtrack.
- **A voiceover** only when the request or the source calls for one (`SKILL.md`).
- **Each storyline says its sound** in one line (`story.md` §2): the bed's feel and tempo, the one moment the music changes, which actions get effects, or silence and why.
- **Short pieces** (a title card, a sting under 10 s, captions or overlays on footage that has its own sound) follow the request and the footage.

## 2. The clock

- **Narrated**: the voice is the clock. Time each beat's start to its anchor word; text lands on the word that says it.
- **Music only**: the music is the clock. Land the payoff and the mark on its strong beats (`npx hyperframes beats`, then `film.md` "On music"); cuts follow the motion, not the drums.
- Let the sound act out the story when it fits: the old way sits near silence, the music opens when the product appears; the music holds back until the payoff.

## 3. Music

The person's own track first, as given. Authorized sourcing uses workspace
media routing, not the uninstalled `/media-use` provider workflow. Source
ranges and fades require explicit edit scope; preserve the supplied master.

With no authorized source for requested music, report the missing input rather
than removing existing sound or silently substituting a silent delivery.

## 4. Effects

Few and exact: every effect has a cause on screen, and too many read as a template.

| Sound             | Only on                                        |
| ----------------- | ---------------------------------------------- |
| click             | a real cursor click on screen                  |
| whoosh            | a scene cut, or a large card moving fast       |
| soft key tick     | text arriving letter by letter or line by line |
| pop               | a badge, chip or number landing                |
| riser into impact | the payoff or the mark, once in the film       |

- Place a clip so its peak lands one frame after its picture (light arrives before sound; a sound early feels wrong sooner than one late): `npx hyperframes audio <file> --json` reports where it hits, and most files peak after their start.
- Each hit sits 3-6 dB over the bed; a bed with most of its energy under 150 Hz plays as nothing on a phone speaker.
- Put every effect on one lane (`format.md` Lanes).
- Rotate two or three takes of a repeated sound; the same whoosh on every cut is the most common tell.
- Over strong music, a typing-heavy film can drop the clicks and keys. No synthesised tones, chimes or dings.

## 5. Levels

Measure against the selected delivery specification without changing the audio.
Normalization, gain changes and limiting require explicit scope. Use supported
read-only diagnostics and the [mixing guide](mixing.md) for authorized edits.
Distinguish measurements from actual listening, and report unavailable
perception as unresolved (`review.md`).

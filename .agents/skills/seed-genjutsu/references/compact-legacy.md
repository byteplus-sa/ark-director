# Compact Legacy

Focused reference for [VFX edit](vfx-edit.md). Read [the entrypoint](vfx-edit.md) for
mode selection and caller responsibilities.

These historical examples apply only to the selected legacy path. Keep source
sound and the full fractional timeline unchanged unless an explicit scope
change is approved. Example SFX-only clauses, extensions and intros do not
authorize sound replacement or timing adaptation; record any approved
derivative with its span, separate hashes and independent audio effects.

- [Alternative: compact format](#alternative-compact-format)
- [Structure patterns (quick reference)](#structure-patterns-quick-reference)
- [Seedance 2.0 input limits (reference)](#seedance-20-input-limits-reference)

## Alternative: compact format

The heading-based structure above is the primary format. For simpler edits or
when the user wants plain-text output, use this compact format instead.

**Output rules:** Plain text — no bold, no headers, no bullets inside the
prompt, no code blocks. A short label above each prompt (e.g. `Shot_2 · Variant
1 — Through the clouds`) is fine; the prompt body stays plain text.

**Compact declarations:**

```text
@source: Original <clip name> — <who/what is in it: subject, wardrobe, setting, action>. Preserve <identity, face, wardrobe, performance, framing, camera and motion> exactly; <what to change>.
@creature: Reference photo of a real <animal> — <fur / face / anatomy notes>. Appearance and fur/skin texture reference only; ignore the photo's background and lighting, do not use it for the environment.
```

**Compact specs line:**

```text
Photoreal. <aspect, default 16:9>. <duration — match the source clip>s. <look / grade>. NON-IP — generic <creature/design>, not based on any brand or character. <SFX only | SFX and source dialogue only>.
```

- Match the source runtime. Propose an extension only when the requested payoff
  needs room; do not execute it without approved scope and verified support.
- NON-IP guardrail belongs in the specs line whenever a creature, armor,
  vehicle, or character design is added.
- Use `SFX only` or `SFX and source dialogue only` only for an explicitly
  selected sound change. Otherwise preserve all source sound unchanged.

**Compact skeleton:**

```text
@source: ...
@creature: ...            (only if a texture reference is used)

Photoreal. 16:9. <N>s. <look/grade>. NON-IP — generic <X>. SFX [and source dialogue] only.

<Continuous shot, same framing as source. Preserved performance. The transformation, with physics and plate interaction. Any timed camera move with semantic + numeric anchor. Lock-down clause: face and identity unchanged; everything else identical to the source.>

SFX [and source dialogue] only: <specific, ordered sounds>.
```

## Structure patterns (quick reference)

- **Add-element:** `@source (preserve all, add effect)` → `specs + NON-IP + SFX only` → `continuous shot, preserved performance, effect igniting/creeping with plate interaction, subject unfazed` → `lock-down clause` → `SFX`.
- **Environment-swap:** `@source (preserve subject + vehicle + rig + motion, replace world)` → `specs + grade for the new world` → `continuous shot from the same rig, new world streaming past with parallax, relight to match or relight-all` → `lock-down` → `SFX`.
- **Creature-on-landmark with timed zoom:** `@source` + `@creature (texture ref)` → `specs + NON-IP + SFX and source dialogue only` → `continuous locked shot, giant photoreal creature integrated on the landmark, subject delivering to camera` → `at ~T / on the line "…", smooth push-in keeping the landmark in frame, creature turns to camera` → `lock-down` → `SFX and dialogue`.
- **Prepended reveal intro (transform + outward move + preserved performance):** `@source (preserve subject + performance + lip-sync + framing, add element on landmark, prepend a telephoto intro)` + `@creature (texture ref)` → `specs + NON-IP + SFX and source dialogue only` → `open tight/telephoto on the added element in isolation for the intro beat, hard or smooth zoom-out at ~T landing on a 100% match of the source composition, then the preserved take plays with exact lip-sync to the quoted line while the added element continues behind` → `budget check (intro + remaining = total)` → `lock-down` → `SFX and dialogue`.

## Seedance 2.0 input limits (reference)

Images ≤ 9; videos ≤ 3 items, total ≤ 15s; audio ≤ 3 MP3s, total ≤ 15s; total
mixed inputs ≤ 12; generation duration 4–15s. A source clip plus a
texture-reference photo fits easily. If a request needs more inputs than
allowed, flag it and say what to prioritize.

> **Exact-model limits**: these are historical snapshots, not permission to
> switch models. If the selected binding cannot support the request, keep the
> conflict unresolved and offer unselected alternatives. `seedance-prompt`
> handles general prompt writing for any exact model; the caller verifies
> operation support and authorizes any execution change.

# Workspace Overlay

**Read before any upstream command or creative recipe.** These local rules
preserve the repository's production, privacy, audio and creative contracts
when re-vendoring. The skills are based on official HyperFrames **v0.10.15**,
commit `d0472870e7be9813b95e80baaecff6f37f725693`; the renderer remains
**0.8.141** by explicit user choice. Updated documentation is not evidence that
a newer command, attribute, lint rule or helper works on that renderer.

## Runtime And Privacy

- Use the repository's `studio_project.py` entrypoints or the pinned privacy
  environment in the [production policy](../../../contracts/production-policy.md).
  `studio_project.py check` and `render` remain the registered production gates.
  Do not change pins, run `upgrade`, select `latest`, install dependencies,
  or install skills globally as a side effect of reading these guides.
- Keep `HYPERFRAMES_SKIP_SKILLS=1`, `HYPERFRAMES_NO_UPDATE_CHECK=1`,
  `HYPERFRAMES_NO_TELEMETRY=1` and `DO_NOT_TRACK=1`.
  Do not send usage beacons or `events`, feedback or search-miss reports.
  Record a useful diagnostic in the project's handoff instead.
- `usage`, `auth`, `open`, `catch-up`, `share`, `publish`, cloud jobs and
  account operations require explicit user scope. Do not read agent login
  state or global HyperFrames memory automatically. Use repository preference
  handling; a skill update does not authorize global preference writes.
- The upstream `plugin-cli.mjs` has a **0.9.80 security floor**, above the
  retained renderer. Preserve that floor. Do not use the launcher to bypass the
  pin or lower its floor to run 0.8.141. Its installation and unattended recipes
  describe upstream deployments, not this workspace's execution policy.
- Before using a newly documented feature, check the pinned command's help
  through an authorized entrypoint and test on a temporary local fixture.
  Missing support is a capability gap: use an already-supported equivalent or
  stop and request a separately scoped runtime upgrade.
  In particular, do not assume `snapshot --review`, timeline edit verbs,
  `memory`, `share`, bundled fonts or newer audio effects exist on 0.8.141.
- Do not run an unreviewed received project on the legacy renderer. Its
  retained pin does not acquire upstream's newer received-project protections;
  inspect the project and request a separately reviewed runtime upgrade.

## Ownership And Routing

The installed catalog and [routing contract](../../../contracts/routing.md)
are authoritative. `hyperframes` is the consolidated composition capability,
not a second production owner. Registered productions retain the installed
production orchestrator, canonical brief, review and approval modes, selected
assets, manifests, task registry and Studio stage gates. Do not start another
intake or overwrite recorded `BRIEF.md` or `STORYBOARD.md` on resume.
Continuity stays with recorded project state.

Scoped questions, holds, diagnostics, edits and render requests remain scoped.
Use the relevant same-skill references directly; never self-dispatch back to
this entry as a missing workflow owner. Do not reconstruct an absent workflow
from memory, download it globally or claim that it ran. If no installed
capability fits, report the gap and return the supported work.

`media-use`, `reverse-any-video`, `style-sampling`, `figma`, `slideshow` and
`remotion-to-hyperframes` are upstream references, not implicit installations.
Check the catalog before dispatch. Provider media work follows the workspace
routing contract and requires its own authorization. No new provider,
HeyGen account, paid service or model is selected by this migration.

## Audio Preservation

**Native generated or supplied audio is sufficient unchanged.** B-roll is not
implicitly silent. Finalization alone does not authorize muting, normalization,
fades, trimming, padding, ducking, carving, replacement, retiming or word surgery.
Preserve independent audio tails and exact supplied masters. A new music bed,
effects or narration requires explicit scope; a film's duration is not consent.
Read-only measurements remain available, but measurements are not listening.

The selectively retained [mixing guide](mixing.md) and
`../audio/scripts/carve.mjs` support explicitly requested or approved audio edits.
Use `--dry-run` first, preserve source masters and inspect written attributes
and actual playback. Do not assume current effect semantics match the old
renderer. Sourcing and generation stay with workspace media routing; no
`media-use` skill or its provider integrations are installed.

For waveform or spectrum data only, the optional
[extraction helper](../audio/scripts/extract-audio-data.py) needs NumPy and
FFmpeg. Check the selected environment first. This helper is unnecessary
for ordinary edits. Report missing tools without installing them or treating
measurements as listening evidence.

## Creative And Language Authority

**Upstream house styles and measured recipes are optional, not acceptance
gates.** The brief controls the look, palette transitions, medium, layout,
coverage and timing. Sparse frames, maximalism, coherent hybrids, repeated
framing and deliberate stillness are valid. There is no minimum number of
decoratives, focal points, layers, eases, transitions or moving elements, and
no universal hard-cut quota. Do not invent new scenes, copy or assets to
satisfy a recipe. A settled brief needs no forced alternatives or enrichment.

Preserve locked brand tokens: font families and weights match, with no
substitutions unless approved. Preserve source scope, readability and seekable
runtime safeguards. Never overlap conflicting transform tweens; no iframes
for captured content; HyperFrames alone controls `.clip` lifecycle.

Preserve approved non-Latin copy and the requested language. Ship licensed
script-covering fonts and verify actual glyph coverage and weights; the newer
bundled-font list is not a promise about the pinned renderer. Use explicit
number locales and language-aware narration timing, not an English word-count
formula applied to every language.

## Review

Follow the repository's review and approval modes. Passing static checks is
not visual or listening approval. Inspect actual rendered frames and playback,
and sound when present; label unavailable perception as unresolved. Use
supported timestamp snapshots when newer review-sheet flags are unavailable.
Do not declare a capability unavailable merely because one upstream reference
assumes a particular agent cannot see or hear.

Skills migration does not authorize production edits, provider calls, external
publishing or rewriting historical request hashes and selected assets.

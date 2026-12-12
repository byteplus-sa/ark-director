# Vendor Provenance

**Skills source:** [official v0.10.15 release](https://github.com/heygen-com/hyperframes/releases/tag/v0.10.15),
commit `d0472870e7be9813b95e80baaecff6f37f725693`.

The installed entrypoints are `hyperframes`, `hyperframes-cli` and
`hyperframes-registry`. Upstream retired the six former domain skills in
[PR #5651](https://github.com/heygen-com/hyperframes/pull/5651).
Composition, motion, design and Studio guidance now live in this skill's
references. No additional provider or workflow skill is installed.

## Local Changes

- [Workspace overlay](workspace-overlay.md) preserves runtime 0.8.141,
  wrapper and privacy controls, production ownership, native audio,
  creative freedom, language portability and actual review requirements.
  Skill updates do not establish runtime compatibility.
- Entrypoint descriptions and execution instructions are adapted to that
  overlay. References load the overlay before upstream recipes.
- `references/mixing.md`, `audio/scripts/carve.mjs`, its tests and dependencies,
  `extract-audio-data.py`, its test and `trusted_program.py` are selectively
  relocated from this release's `skills/media-use/`. The provider entrypoint,
  accounts, generation engines and global memory workflows are not installed.
- The carve helper imports `scripts/lib/regular-file.mjs` instead of
  `recipe-store.mjs`. Its `readRegularFile` function is copied from that
  upstream module without changing behavior, avoiding unrelated global-memory
  dependencies. Other retained audio implementation files keep upstream content.
- `readComposition` also recognizes filesystem aliases of the working folder
  before checking child symlinks. This fixes the upstream regression test on
  macOS, where `/tmp` and `/private/tmp` can name the same working folder.
- The audio extractor uses exact frame boundaries to avoid drift at 24 fps
  and returns zero frames for clips shorter than one frame. Its NumPy test
  covers both cases. Other local changes cover imports, subprocess checks,
  context managers and executable mode. Publication tests protect colliding
  temporary files and original outputs on failure.
- The upstream-only `scripts/literal-media-paths.test.mjs`,
  `scripts/lib/main-module.test.mjs` and
  `scripts/lib/windows-exe-search.test.mjs` require absent monorepo packages
  or excluded provider skills and are not vendored. Standalone helper tests
  and local safety tests cover the retained components instead.
- `LICENSE` is the upstream Apache-2.0 license. Frame-preset font licenses
  remain beside their original assets.

Catalog `upstream_hash` and lock `computedHash` are SHA-256 of each
**unmodified upstream SKILL.md**, not of the adapted local file.
The repository integrity manifest hashes the complete installed local bundles.

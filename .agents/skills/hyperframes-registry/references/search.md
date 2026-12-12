**Workspace override:** Read [workspace rules](../../hyperframes/references/workspace-overlay.md) first. The renderer stays at 0.8.141; newer features need verification. Privacy, native-audio preservation, brief-led choices and the existing production owner override conflicting upstream recipes.

# Searching the catalog

Start with the [workspace catalog route](../SKILL.md). The search features
below describe upstream behavior. Verify support in the pinned runtime before
using any of them. For type and tag filters or a manifest fallback, consult
[discovery](discovery.md). Prefer JSON over the interactive picker, which
installs immediately.

## Search tiers

1. When supported, use `catalog --query "reveal a headline one line at a time" --json`.
   Describe the motion in English, regardless of the video's language. A
   `No searchable words in query` message calls for rephrasing the query.
2. Read `tier`, `tier_detail`, `warnings`, `shown`, `total` and `results`.
   The default `words` tier ranks shared vocabulary locally. The optional
   `on-device` tier ranks meaning and may include `top_score`. Inspect the
   matches without assuming a fixed score threshold.
3. Before enabling `--on-device`, explain its one-time download of about
   **33 MB** for the quantized English model and tokenizer, plus registry
   vectors cached under `~/.hyperframes/`. Obtain consent even in JSON mode.
   See [upstream catalog search](https://hyperframes.heygen.com/developers/catalog-search).
4. `dropped` counts indexed names the registry cannot serve. `unindexed`
   counts registry items missing from the index. These counts may exceed
   `total`. With permission, a supported on-device rerun can refresh an
   incomplete index. A dropped-only mismatch can persist. Report it and
   preserve the user's cache.
5. The cached manifest can outlive its 24-hour refresh window when offline.
   Installation still fetches files over the network. Do not promise an
   offline install.

### Report what the catalog does not have

If neither installed nor searchable items fit, describe the missing effect
and answering tier in the local handoff before hand-authoring it. Leave
`report_gap` unused and keep external feedback disabled.

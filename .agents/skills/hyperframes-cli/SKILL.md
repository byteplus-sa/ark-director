---
name: hyperframes-cli
description: Run HyperFrames checks, snapshots, previews, renders and diagnostics. Use for CLI operations and failures through the pinned workspace entrypoints, with feature support checked before use.
---

**Workspace overlay:** Read [workspace rules](../hyperframes/references/workspace-overlay.md)
first. Use `studio_project.py` or the pinned privacy environment, not the
upstream launcher on this legacy runtime. No usage beacons, automatic upgrades,
global skill installs, feedback or account operations. External actions require
explicit scope. These rules override conflicting upstream recipes below.

# HyperFrames CLI

Run commands through the pinned workspace entrypoints. The user retained
renderer 0.8.141 while updating these skills to v0.10.15. The upstream launcher
requires 0.9.80 or newer and must not have its security floor lowered.
The upstream release needs Node.js 22.19+ and FFmpeg; verify the actual pinned
command's help before using any newer command or flag. Inspect the exit
status and the reported result, especially `doctor --json`'s `.ok`.

## Choose the smallest check

Read only the reference for the requested job. Upstream command examples
in these references describe **v0.10.15**. Use only verified options through
the pinned entrypoints. Never execute unversioned launcher examples directly.

| Job | Workspace route |
| --- | --- |
| Registered production | Use the production owner's `studio_project.py init`, `check` and `render` commands at the required stages |
| Inspect or iterate | Use `studio_project.py hf PROJECT` with `info`, `compositions`, `lint`, `snapshot`, `keyframes`, `compare` or `doctor` |
| Studio preview or selection | Use the same wrapper with `preview --no-open --json`, or inspect an existing selection with supported `--context` or `--selection` flags |
| Reusable components | Use `catalog` or `add` through the wrapper and follow `hyperframes-registry` |
| Other operations | Check the workspace rules and pinned support first. A command listed below does not extend the wrapper allowlist |

Preserve the project's edit history and user changes. Never automate history
sessions, undo, global cleanup, account or desktop commands. Record diagnostic
gaps [locally](references/feedback.md).

## Review and delivery

1. Use lint while iterating. A failed lint may prevent layout or contrast
   sampling, so zero samples leave those checks unresolved.
2. Inspect the changed interval with actual snapshot PNGs. For a full
   composition, inspect each scene's midpoint and the critical transitions.
   Unstyled or tiny content can indicate a mount problem.
3. For a preview, confirm the Studio URL responds and opens the right project.
   If a requested selection is missing, ask for the specific element.
4. Render only within scope after the applicable review and approval gates.
   Verify nonempty output, dimensions and duration with `ffprobe`, inspect
   decoded frames and check playback and sound. A passing check alone never
   authorizes rendering.

## Edit the timeline

These upstream verbs require verified support and explicit edit scope. Use
Studio for manual changes when the pinned runtime lacks them.

- `timeline --json` lists clips with absolute `absStart`/`absEnd`, owning `file` and the `#id` ref the edit commands take (`timeline ids` stamps missing ids).
- `timeline move|trim|split|set|duplicate|delete <ref> … --plan --json` previews one edit; run it again without `--plan`. `--start`, `--end`, `--duration` set one edge or the length.
- An edit is refused when the clip would overlap a neighbour (`--overwrite`, or move the neighbour first) or end past its composition: raise the root's `data-duration` first. No command changes `data-duration`.
- Several edits at once: a JSON file such as `[{"verb": "move", "ref": "#outro", "time": "9"}]`, then `timeline apply plan.json --json`. Each run prints a `receipt`; save it and `timeline undo receipt.json` reverts it.

## Rendering options

For supported non-production work, the upstream options include local
`render --quality looks -o out.mp4` (draft while iterating, delivery for final),
`render --docker --strict` and `render --batch` with per-row variables. Use
the pinned privacy environment and versioned outputs. Hosted renders and
uploads require separate user scope. Keep renders in the foreground when
possible. After a timeout, check the existing process, log and output before
retrying. Report unfinished work honestly.

## When a command fails

| Symptom | Fix |
| --- | --- |
| Chrome missing or won't start | Check the configured browser and `doctor --json` result, including `.ok`. Browser installation needs separate scope |
| A heavy page isn't ready in time | Raise `--timeout` on `check` or `snapshot` |
| Unusual codec looks blank | Keep `--proxy` on (the default) |
| Render slow on Linux | The summary's second line says `screenshot` + `software gpu`: the slow path |
| `capture` fails or writes `BLOCKED.md` | Take nothing from its partial files; retry into a new `-o` folder |
| Disk tight | Preview cleanup with a supported dry run. Preserve unrelated state and `.hyperframes` |

## References

Read the row before running its command.

| Commands | Read |
| --- | --- |
| `init`, `capture`, `skills` | `references/init-and-scaffold.md` |
| `lint`, `check`, motion sidecars, `snapshot` | `references/lint-validate-inspect.md` |
| `compare`, `grade-compare`, `render --batch` | `references/compare-and-batch.md` |
| `beats` | `references/beats.md` |
| `preview`, `play`, `render`, `share`, `publish` (legacy), Studio context | `references/preview-render.md` |
| `doctor`, `browser` | `references/doctor-browser.md` |
| `auth`, `cloud`, template variables | `references/cloud.md` |
| `lambda`, `cloudrun` | `references/lambda.md`, `references/cloudrun.md` |
| `info`, `upgrade`, `compositions`, `timeline`, `docs`, `usage`, telemetry | `references/upgrade-info-misc.md` |
| `--strict` flags, run ids, `clean`, shader lint, JSON paths | `references/conventions.md` |
| `keyframes` | `../hyperframes/references/motion.md` (Seeing motion) |

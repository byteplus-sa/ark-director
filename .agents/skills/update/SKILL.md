---
name: update
description: Update this Git checkout from its remote on explicit request. Preserve local work, resolve conflicts and validate skills. Exclude routine commits, pushes and history rewrites.
---

# Update the repository

Pull the latest remote changes into the current checkout and resolve any conflicts without losing local work.

## Rules

- Never run `git reset --hard`, `git checkout -- .`, `git restore`, `git clean`, `git stash drop` or a force push. Never discard changes you did not create.
- Do not commit or push unless the user asked. A merge commit also needs explicit authorization.
- Untracked and gitignored local state (`.agents/local/`, `projects/`, `.env`, caches) is never touched.

## Steps

0. **Check for git.** Run `git --version` and verify `git rev-parse --show-toplevel` identifies this exact checkout. If both succeed, continue at step 1. Otherwise follow [No git](#no-git).
1. **Inspect.** Run `git status --short --branch`, `git remote` and `git fetch --prune origin`. Note the current branch, its upstream and any uncommitted changes.
2. **Choose the target.** Integrate `origin/<current-branch>` when it exists; on a feature branch also offer `origin/main`. Show `git log --oneline HEAD..<target>` and `git diff --stat HEAD...<target>`.
3. **Check overlap.** Pin the reviewed target with `git rev-parse --verify <target>^{commit}`.
   Compare incoming paths with staged, unstaged, untracked and ignored local
   state. Stop on overlap or protected paths. Never stash automatically.
   For an authorized clean fast-forward use `git merge --ff-only <commit>`.
   If histories diverge, show the difference and obtain explicit approval for
   a merge commit and any conflict strategy before merging the reviewed commit.
4. **Resolve conflicts.** List them with `git diff --name-only --diff-filter=U`. For each file read both sides and decide:
   - Keep both when edits are independent; merge the lines by hand.
   - Generated or derived files (`.agents/catalog/skills.json`, `.agents/catalog/integrity.json`, `skills-lock.json`, README skill table): merge the source lists, then regenerate with `uv run python .agents/scripts/sync_catalog.py --refresh-integrity` (preview first; add `--write` only after inspecting the listed changes).
   - Skill bundles: the `.agents/skills/<name>/` side wins structure; keep `.claude/skills/<name>` as a relative symlink, never a copied directory.
   - Local production state (`projects/`) is never merged or overwritten.
   - When intent is unclear, ask the user with both versions shown.
   Only for an authorized merge, remove conflict markers, stage just resolved files and finish with `git merge --continue`. Keep unrelated staged work out of the merge.
5. **Verify.** Run, from the repository root:
   - `uv sync --locked`
   - `uv run python .agents/scripts/validate_workspace.py --offline`
   - `uv run python -m unittest discover -s tests -v`
   - `git diff --check`
   - `grep -rn '^<<<<<<<\|^>>>>>>>' .agents README.md skills-lock.json` returns nothing.
   Confirm every `.agents/skills/*` has a resolving `.claude/skills/*` symlink.
6. **Report.** State the branch, commits pulled, files conflicted and how each was resolved, check results (pass, fail or not run), and that nothing was pushed. Offer to push when the branch is ahead of its remote.

## Failure handling

- Unrelated histories, a detached HEAD or no upstream: stop and ask.
- A failed check after resolution: fix the cause or report it; do not skip it.
- Ask before aborting a merge that may contain local work.

## No git

Some users have no git, or a copy downloaded as an archive with no `.git` directory. Never install software without asking.

1. Tell the user which case applies and offer two routes: install git (macOS `xcode-select --install` or `brew install git`; Debian/Ubuntu `sudo apt install git`; Windows `winget install Git.Git`), then re-run `/update`; or continue with an archive update below.
2. **Archive update** needs explicit approval to download. Resolve the repository
   and revision from authoritative metadata for this checkout or the user's
   supplied source. If absent or ambiguous, ask for the repository URL and
   branch/tag; never infer them from a copied skill's origin. State the resolved
   archive URL and estimated size before downloading:
   - Download and extract into a new empty directory outside the workspace, such as the scratchpad. Treat the contents as untrusted data and run no code from it.
   - Compare with `diff -rq` against the workspace, excluding `.agents/local/`, `projects/`, `.env`, `.venv`, caches and any other local state.
   - Preview additions and changed files. Without a trusted baseline, treat every differing file as a conflict. Apply only approved changes, preserving backups and guarding against symlinks and path traversal.
   - Never delete local-only files, and never touch `projects/`.
3. Run the step 5 checks, then report as in step 6, noting that no history was available to merge against and nothing was pushed.

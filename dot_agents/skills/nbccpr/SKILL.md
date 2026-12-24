---
name: nbccpr
description: >-
  Create and push branches when the prompt contains `nbccpr` or `NBCCPR`.
  Use when the user wants a branch created, committed, and pushed in one
  workflow using Conventional Branch naming plus Conventional Commit
  messages.
---

# nbccpr

## Parse the command

- Detect `nbccpr` or `NBCCPR` in the prompt; treat it as an explicit
  request to create a branch, commit, and push.
- Expect syntax: `nbccpr <type> [name]`.
- Accept every branch type defined by the Conventional Branch standard
  plus documented local extensions:
  `feature`, `feat`, `bugfix`, `fix`, `hotfix`, `release`, `chore`,
  `perf`, `ai`, `copilot`, `cursor`, `claude`, and `codex`.
- Treat `perf` as the local performance branch type, for example
  `nbccpr perf optimize-query` creates `perf/optimize-query`.
- Treat only the next token, or quoted string, after `<type>` as the
  optional branch name.
- Treat any remaining prompt text as ordinary request context, not as
  `nbccpr` command syntax.
- If no branch name is provided, generate one automatically from the
  workflow-created change scope or intended commit summary after
  inspecting the work.
- Explicit branch names always override auto-generation.
- If the branch name already includes a valid prefix, for example
  `feature/add-login`, validate it with `conventional-branch`. If the
  prefix conflicts with the requested `<type>`, ask for clarification.

## Choose where to work

- Check for staged, unstaged, and untracked changes, and for in-progress
  Git operations before switching branches.
- Use the current checkout when it is clean and safe to switch. Use a
  linked worktree when it protects unrelated changes, an in-progress Git
  operation, or a checkout that needs to remain on its current branch.
- When using a linked worktree, leave the original checkout, index, and
  untracked files alone. Do not stash or switch branches there.
- Treat existing changes as out of scope. If the requested work depends
  on them, stop and ask rather than copying them into the new worktree.

## Create the branch with `conventional-branch`

- Follow the `conventional-branch` skill for allowed prefixes, aliases,
  normalization, validation, and branch creation.
- Read the local specification file through that skill:
  `conventional-branch/references/conventional-branch-specification.md`.
- Resolve the base with `conventional-branch` before creating the branch.
  Both `nbccpr feat` and `nbccpr feature`, along with `nbccpr perf`,
  require `develop` unless the user explicitly selects another base.
  Stop and ask if the required base cannot be resolved.
- Fetch the selected remote base if applicable. Create the branch from
  that base with `git switch -c <branch> <base>` in the current checkout,
  or `git worktree add -b <branch> <path> <base>` for a linked worktree.
  Use a fresh path outside the original checkout for a linked worktree.
  Do not switch to or update a local trunk as an intermediate step.
- Record the exact branch name created by this step. All later commit
  and push actions must use that branch in the chosen checkout.
- Before implementation, report the selected base ref and SHA. Verify
  the new branch's HEAD equals that SHA in the chosen checkout or stop.
- If the branch or path already exists, do not overwrite it.
- Do not invent branch prefixes beyond the Conventional Branch
  standard and documented local extensions in the reference.

## Commit with `conventional-commits`

- Before staging or committing, verify `HEAD` is still on the created
  branch. If branch context drifted, switch back first or stop.
- Follow the `conventional-commits` skill for type, scope, and header
  format.
- Prefer a scope in every commit header. Use the affected component or
  domain and follow the repository's scope rules and established names.
  Omit the scope when no accurate one fits, it only repeats the subject,
  or the repository requires an unscoped header.
- Prefer the commit header that will read best in the published
  changelog, since release tooling may surface only that line.
- Put the essential feature or fix in the short header description;
  commit bodies and PR descriptions are not changelog entry text.
- Choose the type from the actual change, not the requested branch
  type. Use `fix` for faulty skill workflow guidance, `feat` for new
  skill behavior, and `docs` for explanation-only changes.
- Check the repo's release filters through `conventional-commits`;
  do not mislabel a change merely to make it appear in the changelog.
- Use `conventional-commits` to decide whether the work should be one
  commit or multiple commits.
- When multiple valid summaries are possible, choose the one that
  states the shipped result most clearly for a changelog reader.
- Commit only the changes created during the current `nbccpr` run.
- Commit all workflow-created changes that are in scope for this
  `nbccpr` run; do not leave approved workflow-created changes behind
  uncommitted.
- Stage relevant changes only (`git add ...`).
- Split commits when that produces clearer changelog entries, not only
  when files differ by area.
- Commit `README.md` changes separately in a `docs` commit.
- Commit `AGENTS.md` changes separately in a `chore` commit containing
  only agent guides. Never include them in a `docs` commit.
- Never edit or stage `CHANGELOG.md`. If it is modified, stop and ask
  for the release process or tooling that updates it; do not include it
  in commits.
- Do not create empty commits.
- Include a short descriptive body, one to two sentences, that
  explains intent or impact, not just the file changes.
- Use the body for extra context, but make the header clear enough to
  stand alone in a generated changelog.
- Before each commit, read the header without its body and confirm it
  names the concrete outcome in the staged diff. Split unrelated
  outcomes if one header would hide a meaningful change.
- If workflow-created changes and pre-existing changes become mixed
  such that they cannot be separated cleanly, stop and ask instead of
  guessing.

## Push the branch

- Before pushing, verify `HEAD` is still on the created branch.
- Push only the created branch with upstream tracking:
  `git push -u origin <branch-name>`.
- Verify every commit SHA created during this `nbccpr` run is present
  on the pushed branch after the push completes.
- Do not push pre-existing worktree changes; they were intentionally
  excluded from the commits created by this workflow.
- If `origin` is missing, ask for the correct remote name.
- Report any push failures and stop.

## Hand off the branch

- Report the branch and checkout path. If a linked worktree was used,
  leave it in place; the original checkout stays on its original branch
  with its local changes intact.

## Workflow summary

- `nbccpr` owns the end-to-end sequence: parse, choose a checkout, create
  the branch, stage, commit, push, and hand off the branch.
- `conventional-branch` owns branch naming and branch creation
  decisions.
- `conventional-commits` owns commit structure and message decisions.
- Pre-existing worktree changes are always excluded from `nbccpr`
  commits and pushes and remain for the user to handle later.

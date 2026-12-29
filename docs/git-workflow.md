# A small Git workflow

Make one change at a time and review it before saving a checkpoint.

## Check status and review a diff

**VS Code:** open Source Control from the left activity bar. The changed-file list is your status. Select a file to see the diff: removed lines and added lines are shown side by side or inline.

**CLI:**

```text
git status
git diff
```

Status tells you which files are changed, staged, or untracked. Diff shows edits not yet staged. To review staged edits, use `git diff --staged`.

## Create and switch a branch

In VS Code, use the branch name in the lower-left status bar, choose **Create new branch**, and type a short name such as `docs/sensor-setup`. Pick an existing branch from the same menu to switch. Save your work first; switching can be blocked when edits would be overwritten.

In a terminal, the focused commands are:

```text
git switch -c docs/sensor-setup
git switch main
```

If the project uses another default branch name, choose that branch instead of `main`.

## Stage only the intended files

![Illustrative Source Control view showing a single changed file and the diff preview.](../assets/source-control-review.svg)

In Source Control, hover a changed file and choose the **+** next to that file. The file moves to **Staged Changes**. Click the **+** at the section heading only when every listed file belongs in the same commit. Select a staged file to review its staged diff.

Equivalent CLI commands:

```text
git add docs/sensor-setup.md
git add examples/reading.py
```

Stage paths explicitly. If a generated file or unrelated edit appears, leave it unstaged and ask before including it.

## Commit

In VS Code, type a short message in the Source Control message box and choose **Commit**. A useful message says what changed: `docs: explain sensor calibration steps`. If the button says **Commit & Sync**, check whether the project expects you to publish now; committing locally and sharing are separate actions.

Equivalent CLI:

```text
git commit -m "docs: explain sensor calibration steps"
```

Then review status again. If something is still listed, it was not part of that commit.

## Get the latest shared work

In VS Code, use **… → Pull** in Source Control, or use the pull/sync action your repository has configured. Read the resulting status before editing. Equivalent CLI:

```text
git pull
```

Pull updates the current branch from its configured remote. If you do not know the branch/remote setup, ask the maintainer before running it.

## Publish your branch

In VS Code, choose **Publish Branch** when it appears, then check the remote page to confirm the branch exists. Equivalent CLI:

```text
git push -u origin docs/sensor-setup
```

The `-u` links your local branch to the remote branch so later pushes can be shorter. Use the exact remote and branch that the maintainer provided. Never push secrets or private data.

## Before you ask for review

- Run the program or relevant check.
- Look through the complete diff.
- Make sure each changed file belongs to the task.
- Use a commit message a teammate can understand without opening every file.
- Explain what you tried and what you would like reviewed.

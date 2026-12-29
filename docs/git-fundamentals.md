# Git fundamentals

## Git and GitHub

**Git** records versions of files on your computer. It lets you inspect changes and return to an earlier checkpoint. **GitHub** is a hosted service where Git repositories can be shared and reviewed. Git works without GitHub; GitHub does not replace your local Git history.

A **repository** is a project folder plus its history. A local repository lives on your machine. A **remote** is another copy reachable over a network, often on GitHub. A remote named `origin` is a common convention, not a special kind of server.

## The three places to know

![Working files become selected changes, then a saved commit.](../assets/change-path.svg)

- **Working directory:** files you are editing now.
- **Staging area:** the specific edits you intend to include in the next commit.
- **Commit:** a named snapshot in local history. It has an author, time, and message.

Staging is a review step. A file may contain both staged and unstaged edits. You can stage one file or even selected lines; you do not have to stage every change at once.

## Commit and push are different

`git commit` saves a checkpoint in your **local** repository. `git push` sends commits to a configured **remote**. You can commit while offline. A commit is not automatically shared, and pushing does not create a pull request.

`git pull` brings remote commits into your current local branch so you can work from the team's latest version. If Git reports a conflict, stop and ask a teammate to walk through the project-specific process; resolving complicated conflicts is outside this introduction.

## Branches, forks, and pull requests

A **branch** is a named line of work. It lets you try a change without editing the shared default branch directly. A **fork** is your own GitHub copy of somebody else's repository, usually used when you cannot push to the original. A **pull request (PR)** asks the original project to review and combine your branch.

Typical flow:

```text
upstream project → your fork → your local branch → commit → push → pull request
```

For a small club repository, the maintainer may instead give you write access and ask you to push a branch directly to the club repo. Follow that repository's instructions.

## A useful mental model

Think of Git as a camera with a contact sheet. Editing changes the scene; staging frames the next picture; committing saves it in your album; pushing shares the album with the team. A clear commit message is the caption.

# CMC Robotics · IT Cell field guide

**A calm, practical start for people who are new to Git, Python, or both.**

You do not need to arrive knowing everything. This guide helps you make small, reversible changes, understand what your code is doing, and ask useful questions when something breaks.

![A change moves from your working files through a reviewable commit and into the shared project.](assets/change-path.svg)

## Start here

1. Read [Getting started](docs/getting-started.md), then follow [Install Git](docs/installing-git.md) if you need it.
2. Open [Git fundamentals](docs/git-fundamentals.md) for the mental model.
3. Follow [Git workflow](docs/git-workflow.md) and [GitHub collaboration](docs/github-collaboration.md) when you make a team change.
4. Work through [Debugging methodology](docs/debugging-methodology.md), then run the three [debugging examples](examples/debugging/).
5. Try the short [practice exercise](practice/README.md).

## The team loop

```text
Understand the task → make one small change → run it → inspect the diff
       → commit with a clear message → ask for review → learn from feedback
```

This is a learning guide, not a checklist for proving you belong. Start with the smallest step that makes sense and keep notes about what you observe.

## What is included

| Area | Go to |
| --- | --- |
| First setup | [Getting started](docs/getting-started.md) |
| Install Git | [Windows, Linux, and macOS steps](docs/installing-git.md) |
| Git concepts | [Git fundamentals](docs/git-fundamentals.md) |
| Day-to-day changes | [Git workflow](docs/git-workflow.md) |
| Reviews and teamwork | [GitHub collaboration](docs/github-collaboration.md) |
| GitHub screenshots | [Install Git, fork, and open a pull request](docs/installing-git.md) · [Fork and PR walkthrough](docs/github-collaboration.md) |
| A repeatable way to investigate bugs | [Debugging methodology](docs/debugging-methodology.md) |
| Worked example | [Original, refactored, corrected](examples/debugging/) |
| Your turn | [Practice](practice/README.md) |

## Requirements

- Python 3.10 or newer for examples and exercises; no third-party packages.
- Git for local version history. GitHub is optional until a project needs collaboration.
- VS Code is recommended, but any editor and terminal are fine.

The material works on Windows and Linux. Commands show both shell styles where they differ. If your output differs, copy the exact command and error into your notes; that is useful evidence, not a setback.

## Keep learning

Use the docs as a reference while working in real club projects. When instructions in a repository differ, follow that project's `README.md` and ask its maintainer. If you find a confusing step here, open an issue or suggest a small documentation change.

Want to improve this field guide? Start with [Contributing](CONTRIBUTING.md).

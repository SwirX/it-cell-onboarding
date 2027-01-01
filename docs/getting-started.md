# Getting started

## What you need

Install Python 3.10+ and Git. VS Code is optional. If Git is missing, follow [Install Git](installing-git.md). During Python installation on Windows, choose the option to add Python to PATH if offered. Open a **new** terminal after installing so it sees updated PATH values.

Check the tools:

```text
python --version
git --version
```

On some Linux systems, use `python3 --version`. If the command is missing, install Python and Git using your distribution's package manager or ask the lab maintainer. Do not install packages with `pip` for this guide.

## Run a Python file

Open a terminal in the folder containing the file. In VS Code, use **File → Open Folder**, then **Terminal → New Terminal**. Run:

```text
python examples/debugging/original.py
```

On Linux, if `python` points to Python 2 or does not exist, use:

```text
python3 examples/debugging/original.py
```

The Python extension's **Run Python File** action is also fine. Read the terminal output; it is part of the program's behavior.

## Make a small experiment

Before editing, write down what you expect. Change one thing, save, and run the same command again. If the output changes, compare it with your expectation. Undo your edit with the editor if you want; Git can also show the original file later.

## If a command fails

1. Read the first useful error line and note the file and line number.
2. Check that the terminal is in the project folder (`pwd` on Linux; `cd` on Windows PowerShell).
3. Check spelling and capitalization in the path.
4. Copy the command and the complete error into your notes before trying a fix.

You can continue with the Git concepts even if setup needs help. Ask someone to pair with you rather than guessing at system-wide changes.

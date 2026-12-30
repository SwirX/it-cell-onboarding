# Install Git on your laptop

Git is the version-history tool used in the rest of this guide. Install it once, open a fresh terminal, and check that the terminal can find it.

## Windows

1. Open the official [Git for Windows](https://gitforwindows.org/) site.
2. Choose **Download** and run the installer you downloaded.
3. The default installer choices are suitable for this guide. If Windows asks whether to allow the installer, check that the download came from the official site.
4. Close and reopen VS Code or your terminal, then run `git --version`.

![Git for Windows official download page. The Download button starts the installer download.](../assets/git-install-windows.jpg)

The screenshot is a visual reference; the current version number and layout can change.

## Linux

Use your distribution's package manager. On Ubuntu or Debian, for example:

```text
sudo apt update
sudo apt install git
```

Other distributions use different package names or commands. The [official Git installation page](https://git-scm.com/install/linux) lists the current command for common distributions.

![Official Git installation page with package-manager instructions for Linux distributions.](../assets/git-install-linux.jpg)

## macOS

Use the macOS tab on the [official Git installation page](https://git-scm.com/install/mac), or install Apple's command line tools when macOS offers them. Follow the option that matches the tools already on your laptop.

## Confirm it works

Open a **new** terminal and run:

```text
git --version
```

You should see a version number. If the command is not found, restart the terminal or VS Code first. If it still fails, ask for help with the exact command and message; do not change system PATH settings by guesswork.

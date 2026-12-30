# Collaborate on GitHub

## Fork a repository

Open the repository on GitHub and select **Fork**. Choose your account or organization and create the copy. The fork is your remote copy; your computer's clone is a separate local copy. Clone the fork URL shown by GitHub using the green **Code** menu, or use VS Code's **Git: Clone** command from the Command Palette.

![The public CMC IT Cell field guide on GitHub. The Fork control is in the repository header.](../assets/cmc-repository-overview.jpg)

This screenshot shows the guide you are reading. When you fork it, choose **your own account** as the destination; the repository owner cannot make another fork under the same account.

Some organizations disable forking or use team-owned branches instead. Follow the repository's contribution instructions.

## Open a pull request

After pushing your branch, open the repository on GitHub. The **Compare & pull request** prompt may appear; otherwise choose **Pull requests → New pull request**. Select the club repository as the base and your fork/branch as the compare source. Check the direction before creating it.

GitHub checks that the base and compare branches differ before enabling **Create pull request**. For this guide, use `SwirX/it-cell-onboarding` as the base and your branch in your fork as the compare source. The screenshots can look a little different from your account or GitHub's current layout.

![The live CMC guide branch comparison on GitHub, with main as the base and the walkthrough branch as the comparison.](../assets/github-pr-compare.jpg)

Check that the base is the project you want to update and the compare branch is yours. If the direction is reversed, switch the branches before continuing. Then select **Create pull request**, write a short title and description, and create it.

The pull request page becomes the shared review space. Read comments, make any requested update on the same branch, and push it so the pull request includes the new commit. The project maintainer decides when to merge.

![A live pull request in the CMC guide repository, showing its title, base and compare branches, review area, and comments.](../assets/github-pull-request.jpg)

Give the PR a short title and include:

- What changed.
- Why it changed.
- How you checked it.
- Anything you want help reviewing.

Use GitHub's file diff to inspect the final change. A reviewer may leave comments or request changes. Reply with context, make an update on the same branch, commit, and push again; the PR updates automatically. The maintainer decides when to merge.

## Review with care

Review the change, not the person. Ask a specific question when you are unsure, and explain the impact of a suggested edit. A good review can mention one clear improvement and one thing that already works well. Keep credentials, private contact details, and competition secrets out of issues and diffs.

## If you cannot see the expected button

GitHub's labels and layout can change. Look for the same concepts: source branch, target/base branch, compare changes, and open review. If repository permissions hide an action, ask the maintainer rather than making another copy that nobody can review.

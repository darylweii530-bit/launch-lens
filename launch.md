# Launch Plan

## One-liner

LaunchLens is a local-first CLI that scores an open-source repository's launch readiness and writes a shareable `launch-report.md`.

## Target users

- Solo developers preparing to share a new repo.
- Maintainers polishing a README before a release.
- Indie hackers launching small developer tools.
- Researchers publishing reproducible code.
- Security authors releasing PoCs with proper disclaimers.

## Core message

Before you ask people to star, try, or contribute to your repository, run one local command and fix the launch gaps visitors notice first.

## Demo command

```bash
python -m pip install -e .
launch-lens --path . --profile cli
```

## Best screenshot

Capture the terminal output showing:

- `LaunchLens: repository launch readiness`
- selected profile
- score out of 100
- `Strong signals`
- `Fix next`

Also show the generated `launch-report.md` beside the terminal if possible.

## Positioning

LaunchLens is not a linter for code quality. It is a launch-readiness lens for the repository experience: README, install steps, demo proof, license, tests, changelog, and profile-specific trust signals.

## Differentiators

- Local-only, no API key.
- Focused on GitHub first-screen polish.
- Generates a report that can be committed or shared.
- Supports different project profiles instead of a generic checklist.
- Small enough to run before every release.

## Suggested GitHub repository description

Local-first CLI that scores an open-source repo's launch readiness and writes a shareable launch-report.md.

## Suggested pinned comment

If you are about to launch a repo, try this:

```bash
launch-lens --path . --profile cli
```

It gives you a score, highlights strong signals, and tells you what to fix next before sharing the project publicly.

## Launch checklist

- README has a 10-second explanation.
- README includes install and usage commands.
- English and Chinese READMEs link to each other.
- Example output is visible near the top.
- Release notes are published.
- Topics are set on GitHub.
- A screenshot of terminal output is attached to the launch post.
- First issue asks for feedback on additional profiles/checks.

## Feedback questions

- Which project profile should be added next?
- Which launch-readiness checks are missing?
- Should the score be stricter or more forgiving?
- Would you commit `launch-report.md` to your repo or only use it locally?
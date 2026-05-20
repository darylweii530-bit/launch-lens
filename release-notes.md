# LaunchLens v0.1.0

Initial public release of LaunchLens: a local-first CLI for checking whether an open-source repository is ready to launch.

## Highlights

- Scores repository launch readiness out of 100.
- Prints a terminal summary with strong signals and next fixes.
- Generates a shareable `launch-report.md`.
- Runs locally without API keys, network calls, or source uploads.
- Supports multiple project profiles:
  - `cli`
  - `library`
  - `app`
  - `research`
  - `security-poc`

## What it checks

LaunchLens looks for common signals that help visitors trust and try a repository, including:

- README quality and useful sections
- install/setup instructions
- usage examples
- demo links, screenshots, GIFs, or terminal recordings
- license file
- tests or test instructions
- changelog/release notes
- security notes or disclaimers when relevant
- project/package metadata

## Quick start

```bash
python -m pip install -e .
launch-lens --path . --profile cli
```

Generate a report at a custom path:

```bash
launch-lens --path . --profile library --output launch-report.md
```

## Example output

```text
LaunchLens: repository launch readiness
Profile: cli
Score: 78/100
Status: Almost ready

Strong signals
- README.md exists
- License file found
- Test directory found

Fix next
- Add a demo GIF, screenshot, or terminal recording link
- Add release notes or CHANGELOG.md
```

## Validation

Tested with:

```bash
python -m pytest -q
```

## Notes

This first release intentionally uses simple static checks. The goal is to make the score fast, explainable, and safe to run in any local repository.

## Feedback wanted

Please open an issue if you have suggestions for:

- additional checks;
- better scoring weights;
- new project profiles;
- report formatting improvements;
- real-world launch-readiness examples.
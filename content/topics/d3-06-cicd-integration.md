---
id: d3-06
domain: 3
domain-name: Claude Code Configuration & Workflows
weight: 20
title: CI/CD Integration
task-statement: "3.6 Integrate Claude Code into CI/CD pipelines"
scenarios: [5]
---

## Lesson

Claude Code runs interactively by default: it prompts for input and confirmations at the terminal. In a CI/CD pipeline there is no human at the keyboard, so an interactive invocation waits for input that never comes and the job hangs indefinitely. The fix — and the single most-tested fact in this statement — is the `-p` (or `--print`) flag, which runs Claude Code non-interactively: process the prompt, print the result, exit. When a scenario says "the CI job hangs," the answer is `claude -p "..."`.

A pipeline also cannot parse free-form prose. Pair `-p` with `--output-format json`, and add the `--json-schema` flag to enforce a structure on the output, so the run produces machine-parseable findings the pipeline can act on — posting structured review comments on a PR, for instance, or failing the build on specific named categories.

Automated runs still need project context, and CLAUDE.md is the mechanism: a committed project-level CLAUDE.md is read by the headless run just as in an interactive session, carrying your standards into CI. Documenting testing standards there measurably improves generated tests, and providing existing test files in context keeps test generation from duplicating what already exists.

The remaining concept is session context isolation for review. A Claude session that just generated code retains the reasoning that produced it, which biases it toward validating its own work — it is grading its own homework and will miss flaws a fresh reader would catch. Automated review should therefore run in a fresh, independent instance with no memory of writing the code. Related: when a review re-runs after new commits, include the prior findings in context so the run reports only new issues instead of repeating resolved ones.

Finally, know what does not exist. Answer choices offering a `CLAUDE_HEADLESS` environment variable, a `--batch` flag, or stdin redirection as the headless mechanism are inventions — spotting a made-up flag eliminates the option instantly.

## Key facts

- The `-p` (or `--print`) flag runs Claude Code in non-interactive mode for automated pipelines; without it, CI jobs hang waiting for terminal input.
- `--output-format json` combined with the `--json-schema` flag enforces structured, machine-parseable output — e.g., structured findings posted as PR comments.
- CLAUDE.md is the mechanism for providing project context to CI runs; documenting testing standards there improves test generation quality.
- Session context isolation: the session that generated code is less effective at reviewing its own changes, because it retains the reasoning that produced them.
- Automated code review should run in a fresh, independent Claude instance, separate from the session that wrote the code.
- When re-running reviews after new commits, include prior review findings in context so only new issues are reported.
- Provide existing test files in context so generated tests do not duplicate coverage that already exists.

## Exam traps

- Invented mechanisms: a "headless" environment variable, a `--batch` flag, or stdin redirection offered instead of `-p`/`--print` — those features do not exist; eliminate them on sight.
- Letting the same session that wrote the code review it — self-review bias means it validates its own reasoning; the graded answer is a fresh independent instance.
- Parsing Claude's prose output in the pipeline instead of enforcing structure with `--output-format json` and `--json-schema`.
- Re-running reviews from scratch after each commit without prior findings in context, flooding the PR with duplicate reports of already-addressed issues.

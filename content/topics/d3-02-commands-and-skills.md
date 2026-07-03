---
id: d3-02
domain: 3
domain-name: Claude Code Configuration & Workflows
weight: 20
title: Slash Commands & Skills
task-statement: "3.2 Create and configure custom slash commands and skills"
scenarios: [2, 4]
---

## Lesson

Slash commands and skills are the two mechanisms for packaging reusable workflows in Claude Code, and the exam tests both where they live and how they are configured.

A slash command is a saved prompt: drop a markdown file into a commands directory and invoke it with `/name`. Scope follows location. Commands in the project's `.claude/commands/` directory are committed to version control, so everyone who clones the repository gets them — this is the answer whenever a whole team needs the same `/review` or `/generate-tests` command. Commands in `~/.claude/commands/` are user-scoped: personal shortcuts that stay on your machine.

Skills are a step up from saved prompts. A skill is a folder in `.claude/skills/` containing a `SKILL.md` file, and Claude loads it on demand rather than at every session start. The `SKILL.md` frontmatter is where the configuration power lives, and three options are exam favorites. `allowed-tools` restricts which tools the skill may use — a review skill limited to read operations cannot accidentally write or delete anything. `argument-hint` documents the parameters a skill expects, prompting the developer for required arguments they forgot to supply. And `context: fork` runs the skill in an isolated sub-agent context: the skill's messy exploratory work — file reads, searches, verbose logs — happens in the background, and only the synthesized result returns to the main conversation. Reach for `context: fork` whenever a skill produces verbose output that would otherwise pollute the primary reasoning context.

Two placement decisions round out the topic. First, skills versus CLAUDE.md: CLAUDE.md is always loaded, so it should carry universal standards; skills load on demand, so occasional workflows belong there rather than bloating every session. Second, teams share skills through the project, but individual developers can create personal variants of team skills when their workflow differs.

Expect scenario questions about making a command available to everyone who clones, restricting what a skill can touch, and containing verbose skill output — each maps to one specific mechanism.

## Key facts

- Project-scoped commands live in `.claude/commands/` and are shared through version control; user-scoped commands live in `~/.claude/commands/` and stay personal.
- "The whole team needs a `/review` command on clone" → create it in `.claude/commands/` in the project repository.
- Skills live in `.claude/skills/` as folders with `SKILL.md` files configured via YAML frontmatter.
- `context: fork` runs a skill in an isolated sub-agent context so verbose output stays out of the main conversation and only the final result returns.
- `allowed-tools` frontmatter restricts a skill's tool access — e.g., a review-only skill gets read operations, preventing accidental destructive writes.
- `argument-hint` frontmatter prompts developers for required parameters they did not supply.
- Decision rule: CLAUDE.md holds always-loaded universal standards; skills hold on-demand workflows.
- Developers can create personal variants of team skills to customize shared workflows.

## Exam traps

- Placing a team command in the home-directory commands folder — it never reaches teammates; project `.claude/commands/` is the shared location.
- Stuffing an occasional workflow into CLAUDE.md (always loaded, tokens on every session) when an on-demand skill is the right container.
- Handling a skill's verbose output with prompt instructions ("be concise") instead of the structural fix, `context: fork`.
- Trusting a prompt to keep a review skill from writing files instead of restricting it with `allowed-tools` — the frontmatter guarantee beats the instruction.

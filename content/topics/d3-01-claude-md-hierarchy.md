---
id: d3-01
domain: 3
domain-name: Claude Code Configuration & Workflows
weight: 20
title: CLAUDE.md Hierarchy
task-statement: "3.1 Configure CLAUDE.md files with appropriate hierarchy, scoping, and modular organization"
scenarios: [2, 5]
---

## Lesson

Every Claude Code session starts with no knowledge of your project. CLAUDE.md files fix that: they are standing instructions that Claude Code reads automatically at session start and stitches into the system prompt. Because they load on every boot, where you put them and how you organize them matters as much as what they say.

There are three levels in the hierarchy. User-level lives at `~/.claude/CLAUDE.md` in your home directory: it applies to every project on your machine but belongs to you alone — it is never committed, so nothing in it reaches teammates. Project-level lives in the repository (root `CLAUDE.md` or `.claude/CLAUDE.md`), travels through version control, and applies to everyone who clones. Directory-level files sit inside a subfolder and scope their instructions to work in that folder.

The exam's favorite diagnostic flows directly from this: a rule that works perfectly for one developer but is ignored on every teammate's machine is sitting at user level. It never entered git, so their clones never saw it. The fix is always to move the rule to the project-level file, not to rewrite the rule itself. Any team-shared convention — "run lint before commit," naming standards, architecture decisions — belongs at project level.

The second theme is modular organization. A single monolithic CLAUDE.md that has absorbed every preference, style rule, and convention gets injected in full at every session start, wasting tokens on content that rarely applies. The remedy is to keep the root file lean and use the `@import` syntax to reference external files selectively, and to break topic-specific material into focused files under `.claude/rules/` (for example, one file for database conventions and another for API security). When behavior drifts and you are not sure which instructions are actually active, the `/memory` command shows exactly which memory files are loaded in the current session — check it before guessing.

Expect questions that hand you a symptom (teammate not getting standards, token bloat, mystery behavior) and ask which level or mechanism is at fault.

## Key facts

- The hierarchy has three levels: user (`~/.claude/CLAUDE.md`), project (root `CLAUDE.md` or `.claude/CLAUDE.md`), and directory-level files scoped to a subfolder.
- User-level settings apply only to that user; instructions in `~/.claude/CLAUDE.md` are not shared with teammates because they never enter version control.
- Project-level CLAUDE.md is committed to the repo and ships with every clone — the correct home for team-wide conventions.
- Diagnostic pattern: a rule that works for one developer but not teammates is trapped in a user-level file; move it to project level.
- The `@import` syntax references external files from CLAUDE.md, keeping the root file modular instead of monolithic.
- The `.claude/rules/` directory organizes topic-specific rule files (e.g., database conventions, API security) split out of a large CLAUDE.md.
- The `/memory` command verifies which memory files are currently loaded — the first step when diagnosing configuration drift.
- CLAUDE.md content is injected automatically at session start, so an oversized monolithic file costs tokens on every session.

## Exam traps

- Any option that fixes "teammates don't get the standards" by rewording the rule or strengthening the prompt is wrong — the root cause is placement (user level vs project level), not phrasing.
- Putting team-shared configuration in the home-directory file is the classic wrong answer; it can never reach version control.
- Options that keep everything in one giant always-loaded CLAUDE.md (treating it as a knowledge base) lose to `@import` plus focused `.claude/rules/` files.
- Guessing at which instructions are active instead of running `/memory` — the exam rewards verifying loaded memory files over speculation.

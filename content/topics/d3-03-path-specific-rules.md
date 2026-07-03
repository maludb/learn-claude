---
id: d3-03
domain: 3
domain-name: Claude Code Configuration & Workflows
weight: 20
title: Path-Specific Rules
task-statement: "3.3 Apply path-specific rules for conditional convention loading"
scenarios: [2, 4]
---

## Lesson

Path-specific rules solve a problem the CLAUDE.md hierarchy cannot: applying a convention to a *kind of file* rather than a *location*. A rule file in `.claude/rules/` can carry a YAML frontmatter `paths` field containing glob patterns, and Claude Code loads that file only when it is editing files that match. Testing conventions activate only while touching test files; React component standards activate only for component files; database rules only for database code. The rest of the time, none of that content occupies context.

This conditional loading has two payoffs the exam cares about. The first is context economy: conventions that always load — whether in a monolithic CLAUDE.md or scattered directory files — spend tokens on rules that are irrelevant to the current edit, and irrelevant context degrades focus. Path-scoped rules load exactly when they apply and stay out of the way otherwise.

The second payoff is the decisive one in scenario questions: glob patterns work when file types are spread across directories. Directory-level CLAUDE.md files scope rules to a folder, which is fine when a codebase keeps all its tests in one place. But real projects put test files alongside the code they test, across dozens of directories. A per-directory approach would mean duplicating the same rules file everywhere. A single `.claude/rules/` file with a pattern like `**/*.test.py` in its `paths` frontmatter covers every test file in the repository, wherever it lives.

The canonical exam scenario gives a team distinct conventions for React components, API handlers, and database models, with test files spread throughout the codebase, and asks how to apply each set of conventions to the right files. The graded answer is rule files in `.claude/rules/` with YAML frontmatter glob patterns — explicitly beating per-directory CLAUDE.md files. When you see conventions keyed to file type rather than file location, that is the signal.

Remember the three-way decision rule: CLAUDE.md for universal always-loaded standards, skills for on-demand workflows, and path-specific rules for conventions scattered across the codebase.

## Key facts

- `.claude/rules/` files support YAML frontmatter `paths` fields containing glob patterns that control when the rule file activates.
- Path-scoped rules load only when Claude edits files matching the glob, reducing irrelevant context in every other session.
- Glob-pattern rules beat directory-level CLAUDE.md files when file types are spread across directories — e.g., test files living alongside code throughout the repo.
- A single rule file with a pattern like `**/*.test.py` covers matching files everywhere, with no per-directory duplication.
- Canonical scenario: distinct conventions for React components, API handlers, and DB models with tests spread throughout → rule files with frontmatter glob patterns.
- Conditional loading saves tokens and prevents cross-contamination, such as styling conventions being applied to database scripts.
- Decision rule: CLAUDE.md = universal standards, skills = on-demand workflows, path rules = file-type conventions scattered across the codebase.

## Exam traps

- Choosing per-directory CLAUDE.md files for conventions keyed to file type — when tests or components are spread across many directories, that means duplication; glob-based path rules are the graded answer.
- Dumping all file-type conventions into the root CLAUDE.md so they load on every session — path rules exist precisely to avoid this always-loaded cost.
- Confusing scoping mechanisms: directory-level CLAUDE.md scopes by location, `paths` frontmatter scopes by pattern; questions hinge on which dimension the scenario describes.

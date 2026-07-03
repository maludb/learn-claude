---
id: d2-05
domain: 2
domain-name: Tool Design & MCP Integration
weight: 18
title: Built-in Tools (Read, Write, Edit, Bash, Grep, Glob)
task-statement: "2.5 Select and apply built-in tools (Read, Write, Edit, Bash, Grep, Glob) effectively"
scenarios: [4]
---

## Lesson

Claude Code ships with a small set of built-in tools, and the exam tests whether you can pick the right one for a given job — mostly in the developer-productivity scenario, where an agent explores an unfamiliar legacy codebase.

The pair most often confused is Grep and Glob, and the one-liner to memorize is: Grep searches contents, Glob matches names. Grep scans file *contents* for text patterns — finding every caller of a function, hunting an error message, tracing usage of a function through wrapper modules. Glob matches file *paths* by pattern — `**/*.test.js` for every test file, `*.py` to scope a migration — without reading any file contents, which makes it fast and token-cheap.

For file operations: Read loads a file into context, Write replaces a file's contents entirely, and Edit makes targeted modifications by matching a unique text string. Edit deliberately anchors on unique strings rather than line numbers, because language models are unreliable at counting lines across large files — an edit aimed at "line 412" can land a few lines off and corrupt the code, while a unique-string anchor is immune to line-number drift. The trade-off: if the anchor text is not unique (imagine `return true` appearing fifty times), Edit fails. The fallback is Read the full file, then Write the complete modified version.

The exam also cares about *strategy*, not just selection. Reading every file up front exhausts the context window before any real work happens. The graded pattern is incremental understanding: start with Grep to locate entry points and relevant symbols, then Read files selectively, following imports and tracing execution flow from there. Bash covers everything else — running commands, tests, and build steps.

Expect straight selection questions ("find every `.py` file" → Glob; "find every call site of this function" → Grep) and mechanics questions about why Edit works the way it does and what to do when it cannot find a unique anchor.

## Key facts

- Grep searches file contents for patterns — function names, error messages, call sites; Glob matches file paths by name or extension pattern.
- Mnemonic: Grep is for contents, Glob is for names.
- Glob works on paths without reading file contents, making it fast and token-efficient for scoping work by file type.
- Read loads full file contents into context; Write overwrites an entire file.
- Edit performs targeted modifications via unique text matching — not line numbers, because models miscount lines over large contexts and unique strings are immune to line-number drift.
- Edit fails when the anchor text is not unique in the file; the fallback is Read the full file plus Write the complete modified file.
- Build codebase understanding incrementally: start with Grep to find entry points, then Read selectively following imports — do not read all files upfront.
- Tracing a function's usage across wrapper modules is a Grep job (content search across the codebase).

## Exam traps

- Answers that use Glob to search inside files or Grep to find files by extension — swapped roles are the standard distractor pair.
- "Read every file in the module first, then analyze" — exhausts context; the graded strategy is Grep-first incremental exploration.
- Expecting Edit to target changes by line number, or treating a failed Edit (non-unique match) as a dead end instead of falling back to Read + Write.

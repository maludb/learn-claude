# claude-cert-prep Plugin Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build the publishable claude-cert-prep Claude Code plugin: 3 skills (quiz / progress / mock-exam), 30 topic lessons, ~150-question curated bank, once-per-day SessionStart greeting hook, marketplace packaging.

**Architecture:** Content-driven plugin. Skills are markdown instructions that read lesson/bank files shipped in `content/` and read/write user progress markdown in `${CLAUDE_PLUGIN_DATA}`. The only executable code is `scripts/session-start.sh` (hook) and `tools/lint_bank.py` (build-time content validator). See `docs/plans/2026-07-02-claude-cert-prep-plugin-design.md` for the validated design — read it before starting.

**Tech Stack:** Claude Code plugin system (plugin.json / skills / hooks / marketplace), bash, python3 (stdlib only).

**Source material (gitignored `research/`, all paths relative to repo root):**
- `research/exam-blueprint.md` — official exam facts + Domain 1 task statements 1.1–1.7
- `research/notes/domains-2-5-task-statements.md` — task statements 2.1–5.6 + 16 sample questions
- `research/notes/{kashef-flashgenius,preporato-fediaev-baleelo,exampro-practice,ai-native-tpm}.md` — study content, distractor archetypes, ~50 reconstructed practice questions (STYLE REFERENCE ONLY — never copy verbatim; prior-art repo is unlicensed)
- `research/README.md` — orientation

**Conventions:**
- Topic IDs: `d<domain>-<nn>` matching task statements in order (d1-01…d1-07, d2-01…d2-05, d3-01…d3-06, d4-01…d4-06, d5-01…d5-06) = 30 topics
- Question IDs: `<topic-id>-q<nn>` (e.g. `d1-01-q03`)
- Bank size: 5 questions per topic → 35/25/30/30/30 per domain = 150 total
- Commit after every task with `Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>`

---

### Task 1: Plugin manifest + marketplace scaffolding

**Files:**
- Create: `.claude-plugin/plugin.json`
- Create: `.claude-plugin/marketplace.json`

**Step 1: Write `.claude-plugin/plugin.json`**

```json
{
  "name": "claude-cert-prep",
  "displayName": "Claude Certification Prep",
  "description": "Study coach for the Claude Certified Architect - Foundations (CCA-F) exam: topic lessons, exam-realistic practice questions, progress tracking, and mock exams.",
  "version": "0.1.0",
  "author": { "name": "Edward Honour", "email": "edward.honour@gmail.com" },
  "license": "MIT",
  "keywords": ["certification", "cca-f", "exam-prep", "quiz", "anthropic"]
}
```

**Step 2: Write `.claude-plugin/marketplace.json`** (repo doubles as its own marketplace)

```json
{
  "name": "claude-cert-prep",
  "owner": { "name": "Edward Honour" },
  "plugins": [
    {
      "name": "claude-cert-prep",
      "source": "./",
      "description": "Study coach for the Claude Certified Architect - Foundations (CCA-F) exam."
    }
  ]
}
```

**Step 3: Validate**

Run: `jq . .claude-plugin/plugin.json .claude-plugin/marketplace.json`
Expected: both print without error.

**Step 4: Commit** — `feat: plugin manifest and marketplace scaffolding`

---

### Task 2: Bank lint script (TDD)

The validator that every content task depends on. Checks bank files for: unique question IDs, valid topic tags, exactly 4 options A–D, `**Answer:** <A-D>`, non-empty explanation, per-domain counts.

**Files:**
- Create: `tools/lint_bank.py`
- Test: `tests/test_lint_bank.py` (plain python3 asserts, no pytest dependency)

**Step 1: Write the failing test**

`tests/test_lint_bank.py` — builds two in-memory fixtures and asserts on `lint_text()`:

```python
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
from lint_bank import lint_text

GOOD = """### Q d1-01-q01
topic: d1-01
scenario: Customer Support Resolution Agent
**Stem:** An agent loop keeps running after the model answers. What signals completion?
- A) The assistant text contains the word "done"
- B) stop_reason is "end_turn"
- C) The iteration cap is reached
- D) The last tool result is empty
**Answer:** B
**Explanation:** The loop continues on "tool_use" and terminates on "end_turn"; text-parsing and iteration caps are documented anti-patterns.
"""

BAD = GOOD.replace('**Answer:** B', '**Answer:** E').replace('d1-01-q01', 'd1-01-q01')  # bad answer letter
DUP = GOOD + "\n" + GOOD  # duplicate ID

errs = lint_text(GOOD, known_topics={"d1-01"})
assert errs == [], f"good fixture should lint clean, got {errs}"
errs = lint_text(BAD, known_topics={"d1-01"})
assert any("answer" in e.lower() for e in errs), f"expected answer error, got {errs}"
errs = lint_text(DUP, known_topics={"d1-01"})
assert any("duplicate" in e.lower() for e in errs), f"expected duplicate error, got {errs}"
errs = lint_text(GOOD, known_topics={"d9-99"})
assert any("topic" in e.lower() for e in errs), f"expected unknown-topic error, got {errs}"
print("OK")
```

**Step 2: Run it, verify it fails** — `python3 tests/test_lint_bank.py` → `ModuleNotFoundError: lint_bank`

**Step 3: Implement `tools/lint_bank.py`**

- `lint_text(text, known_topics) -> list[str]`: split on `^### Q `, per block validate: ID matches `d[1-5]-\d{2}-q\d{2}`, `topic:` in known_topics, exactly 4 option lines `- A)`…`- D)`, one `**Answer:** [A-D]`, `**Explanation:**` with ≥20 chars; collect duplicate IDs across blocks.
- `main()`: for each `content/bank/domain-*.md`, derive known_topics from `content/topics/*.md` filenames, print errors, exit 1 if any; also print per-domain question counts.

**Step 4: Run test, verify pass** — `python3 tests/test_lint_bank.py` → `OK`

**Step 5: Commit** — `feat: question bank lint script with tests`

---

### Task 3: Topic lesson files — Domain 1 (7 files)

**Files:** Create `content/topics/d1-01-agentic-loops.md` … `d1-07-session-state.md`

**Step 1: Establish the topic file format** (used by all 30):

```markdown
---
id: d1-01
domain: 1
domain-name: Agentic Architecture & Orchestration
weight: 27
title: Agentic loops & stop_reason mechanics
task-statement: "1.1 Design and implement agentic loops for autonomous task execution"
scenarios: [1, 3]
---

## Lesson
(~300 words: what it is, how it works, why the exam cares)

## Key facts
- (5-10 bullet facts drawn from the official Knowledge/Skills bullets)

## Exam traps
- (2-4 documented distractor patterns for this topic)
```

**Step 2: Generate the 7 Domain 1 files.** Dispatch a subagent with: the format above, `research/exam-blueprint.md` (Domain 1 task statements are verbatim-official there), and `research/notes/ai-native-tpm.md` + `research/notes/kashef-flashgenius.md` for lesson color and traps. One file per task statement 1.1–1.7. Lessons must be written fresh in plain instructional prose.

**Step 3: Verify**

Run: `ls content/topics/d1-*.md | wc -l` → `7`; spot-read one file for format compliance; `grep -L '^## Exam traps' content/topics/d1-*.md` → empty (every file has the section).

**Step 4: Commit** — `feat: Domain 1 topic lessons (7 task statements)`

---

### Task 4: Topic lesson files — Domains 2–5 (23 files)

**Files:** Create `content/topics/d2-01*.md` … `d5-06*.md` (5+6+6+6 files)

**Step 1: Generate via 4 parallel subagents** (one per domain), same format and rules as Task 3. Primary source: `research/notes/domains-2-5-task-statements.md`. Color/traps: `research/notes/ai-native-tpm.md` (has per-domain subtopics), `research/notes/preporato-fediaev-baleelo.md` (distractor traps), `research/notes/exampro-practice.md`.

**Step 2: Verify** — `ls content/topics/*.md | wc -l` → `30`; `grep -L '^## Exam traps' content/topics/*.md` → empty; frontmatter `id:` values match filenames: quick check with `for f in content/topics/*.md; do grep -q "id: $(basename $f | cut -d- -f1-2)" $f || echo BAD $f; done` → no output.

**Step 3: Commit** — `feat: Domain 2-5 topic lessons (23 task statements)`

---

### Task 5: Question bank — all 5 domains (150 questions)

**Files:** Create `content/bank/domain-1.md` … `domain-5.md`

**Step 1: Question format** (what lint_bank.py enforces) — see Task 2 fixture. Every question: scenario framing from the official 6-scenario bank, stem testing ONE task-statement bullet, 4 options with distractors built on the documented archetypes (plausible-but-anti-pattern, right-answer-wrong-layer, works-but-violates-constraint), answer, explanation that says why each wrong option is wrong.

**Step 2: Generate via 5 parallel subagents** (one per domain; 5 questions per topic in that domain). Inputs per subagent: the domain's topic files from `content/topics/` (ground truth), `research/notes/*` digests for style/traps. HARD RULE in every subagent prompt: questions must be original — the ~50 reconstructed questions and prior-art repo are style references only; never reproduce their stems or options.

**Step 3: Lint** — `python3 tools/lint_bank.py` → 0 errors, counts `35/25/30/30/30`.

**Step 4: Review pass.** Dispatch one reviewer subagent per domain: for each question, confirm (a) it tests its tagged task statement, (b) the keyed answer is actually correct per the topic file, (c) distractors are defensibly wrong. Fix or regenerate flagged questions, re-lint.

**Step 5: Commit** — `feat: curated 150-question bank across 5 domains`

---

### Task 6: SessionStart hook script (TDD)

**Files:**
- Create: `scripts/session-start.sh` (executable)
- Create: `hooks/hooks.json`
- Test: `tests/test-session-start.sh`

**Step 1: Write the failing test** `tests/test-session-start.sh`:

```bash
#!/bin/bash
set -e
SCRIPT="$(dirname "$0")/../scripts/session-start.sh"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT

# 1. unset data dir -> silent success
OUT=$(CLAUDE_PLUGIN_DATA= bash "$SCRIPT"); [ -z "$OUT" ] || { echo "FAIL: expected silence when CLAUDE_PLUGIN_DATA unset"; exit 1; }

# 2. first run of the day -> emits additionalContext JSON and stamps date
OUT=$(CLAUDE_PLUGIN_DATA="$TMP" bash "$SCRIPT")
echo "$OUT" | jq -e '.hookSpecificOutput.additionalContext' >/dev/null || { echo "FAIL: no additionalContext"; exit 1; }
[ "$(cat "$TMP/last-greeted")" = "$(date +%F)" ] || { echo "FAIL: date not stamped"; exit 1; }

# 3. second run same day -> silent
OUT=$(CLAUDE_PLUGIN_DATA="$TMP" bash "$SCRIPT"); [ -z "$OUT" ] || { echo "FAIL: expected silence on second run"; exit 1; }

# 4. with progress.md present -> greeting includes a personalized line
rm "$TMP/last-greeted"; printf '## Summary\nTotal answered: 42 | Overall: 71%%\n' > "$TMP/progress.md"
OUT=$(CLAUDE_PLUGIN_DATA="$TMP" bash "$SCRIPT")
echo "$OUT" | grep -q "42" || { echo "FAIL: no personalization"; exit 1; }
echo "PASS"
```

**Step 2: Run, verify fail** — `bash tests/test-session-start.sh` → fails (script missing).

**Step 3: Implement `scripts/session-start.sh`:** exit 0 silently if `CLAUDE_PLUGIN_DATA` empty; mkdir -p it; compare `last-greeted` to `date +%F`, exit 0 if equal; else stamp, read the `Total answered` summary line from `progress.md` if present ("New student" otherwise), emit compact JSON: `{"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": "<instruction to offer certification study, with the stats line; if user declines, drop it and proceed with their work>"}}`. `chmod +x`.

**Step 4: Run test, verify PASS**, and `jq` the JSON output once manually.

**Step 5: Write `hooks/hooks.json`:**

```json
{
  "hooks": {
    "SessionStart": [
      { "type": "command", "command": "\"${CLAUDE_PLUGIN_ROOT}\"/scripts/session-start.sh" }
    ]
  }
}
```

**Step 6: Commit** — `feat: once-per-day SessionStart greeting hook with tests`

---

### Task 7: Quiz skill

**Files:** Create `skills/quiz/SKILL.md`

**Step 1: Frontmatter** — name `quiz`; description must carry the natural-language triggers (cap: description ≤1024 chars):

```yaml
---
name: quiz
description: Interactive study session for the Claude Certified Architect (CCA-F) certification exam. Use when the user says things like "help me prepare for the Claude certification exam", "quiz me", "let's study for the cert", "practice CCA-F questions", or names an exam domain to drill (agentic architecture, MCP, Claude Code, prompt engineering, context management).
argument-hint: "[optional domain or topic, e.g. 'mcp' or 'd3']"
---
```

**Step 2: Body** — instructions implementing the design's 5-step loop exactly (design doc §Quiz skill):
1. Resolve data dir (`${CLAUDE_PLUGIN_DATA}`); if `progress.md` missing → orientation (exam facts table from design doc) and create `progress.md` (30-row table, zeros) + `history.md`
2. Topic selection: filter by user-arg if given; else score = domain-weight × need (unseen=3, accuracy<70%=2, else 1/days-since-seen) — pick max, tie-break random
3. Teach from `${CLAUDE_PLUGIN_ROOT}/content/topics/<id>.md`
4. Drill: 5 questions via AskUserQuestion, ONE per call, options labeled A–D. Select bank questions for the topic whose IDs are NOT in `history.md`; if fewer than 5, generate the remainder (style guide: one task-statement bullet per stem, scenario framing, 3 distractor archetypes — enumerate them in the skill body). After each answer: verdict, explanation, why each distractor is wrong.
5. Record: update the topic's row in `progress.md` (seen+1, asked+5, correct+n, accuracy, date) and header totals; append history entry `- 2026-07-02 quiz d1-01: q01 ✓ B, q03 ✗ A(correct C), ...`; show mini-summary; offer next/switch/stop.

**Step 3: Verify** — read back for: no absolute personal paths, every file reference via `${CLAUDE_PLUGIN_ROOT}`/`${CLAUDE_PLUGIN_DATA}`, description ≤1024 chars (`awk` the frontmatter and `wc -c`).

**Step 4: Commit** — `feat: quiz skill (teach-then-drill study sessions)`

---

### Task 8: Progress skill

**Files:** Create `skills/progress/SKILL.md`

Frontmatter description triggers: "how am I doing", "certification progress", "am I ready for the exam", "study report". Body implements design §Progress: read both files; render (a) readiness — per-domain accuracy weighted 27/18/20/20/15 → projected scaled score `100 + 900×weighted_accuracy` vs 720 line, with per-domain "insufficient data" flags (<10 asked); (b) text bar chart; (c) 30-topic coverage map (untouched/seen/strong ≥80%); (d) 2–3 recommended next topics with reasons; practice vs exam-mode stats separated. If no progress files: say so, offer to start a first session.

Verify (no personal paths, char cap) and commit — `feat: progress report skill`.

---

### Task 9: Mock-exam skill

**Files:** Create `skills/mock-exam/SKILL.md`

Frontmatter triggers: "mock exam", "practice exam", "exam simulation", "test me like the real exam". Body: 60 questions proportioned 16/11/12/12/9 by domain (matches 27/18/20/20/15), drawn from bank across 4 randomly-chosen official scenarios, generating extras where the bank is thin; no explanations until the end (exam-realistic); note start time, report elapsed vs 120-min limit; final report = scaled score (100+900×fraction correct), pass/fail vs 720, per-domain breakdown; append to `history.md` tagged `exam-mode`; update `progress.md` totals.

Verify and commit — `feat: mock exam simulation skill`.

---

### Task 10: README

**Files:** Create `README.md`; Modify: `.claude-plugin/plugin.json` (bump nothing — first release stays 0.1.0)

Contents: what it is (with a 3-line demo transcript), install (`/plugin marketplace add <gh-user>/claude-cert-prep` → `/plugin install claude-cert-prep@claude-cert-prep`), the three skills + natural-language triggers, where progress lives, exam facts table, **prominent disclaimer**: unofficial community project, not affiliated with or endorsed by Anthropic; exam details change — verify against the official Skilljar page; content current as of July 2026. MIT license file too (`LICENSE`).

Commit — `docs: README with install guide and disclaimer`.

---

### Task 11: Local install smoke test

No files — verification gate before publishing.

1. `claude plugin marketplace add /Users/user/learn-claude/claude-cert-prep` (or `/plugin marketplace add` in an interactive session), install the plugin
2. Fresh-user test: temporarily `mv` any existing `~/.claude/plugins/data/claude-cert-prep` aside; new session → hook greets (first of day); accept → orientation runs, files created with 30 rows
3. Quiz round: answer 5 questions (mix right/wrong); confirm `progress.md` row + `history.md` entry update correctly
4. "How am I doing?" → report renders, readiness flagged insufficient-data
5. Same-day second session → hook silent; next-day simulation: edit `last-greeted` to yesterday → hook greets with personalized stats line
6. Bank-exhaustion: ask same topic repeatedly until bank thin → generated questions appear and follow format
7. Restore any moved data dir

Fix anything broken (each fix: failing observation → fix → re-verify → commit).

---

### Task 12: Publish to GitHub — CONFIRM WITH USER FIRST

Ask Edward: repo name (`claude-cert-prep`), public visibility, under which account. Then:
`gh repo create claude-cert-prep --public --source . --push`
Post-publish: install from GitHub in a clean test (`/plugin marketplace add <user>/claude-cert-prep`), verify skills load. Update README install line with the real repo path if it differs. Final commit + push.

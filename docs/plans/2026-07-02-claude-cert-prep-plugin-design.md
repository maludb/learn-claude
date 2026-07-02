# claude-cert-prep Plugin — Design

Validated 2026-07-02 through brainstorming with Edward. Goal: a publishable Claude Code plugin that helps users prepare for the **Claude Certified Architect – Foundations (CCA-F)** exam.

## Decisions (from brainstorming)

| Decision | Choice |
|---|---|
| Quiz format | Exam-realistic MCQ only: scenario-grounded stem, 4 options (1 correct + 3 distractors), teach topic first |
| Question source | Curated bank (~150 questions) shipped in plugin + live generation when a topic's bank runs thin |
| Progress storage | User-level: `${CLAUDE_PLUGIN_DATA}` (persists across sessions/projects/updates), human-readable markdown |
| Greeting hook | SessionStart, once per day |
| Distribution | Publishable standalone GitHub repo, marketplace-ready |

## Repo layout

```
claude-cert-prep/
├── .claude-plugin/
│   ├── plugin.json              # name, version, description, author
│   └── marketplace.json         # repo doubles as its own marketplace
├── skills/
│   ├── quiz/SKILL.md            # main study session
│   ├── progress/SKILL.md        # "how am I doing" report
│   └── mock-exam/SKILL.md       # 60-question exam simulation
├── content/
│   ├── topics/                  # 30 lesson files, one per official task statement (d1-01 … d5-06)
│   └── bank/                    # curated questions, one file per domain (domain-1.md … domain-5.md)
├── hooks/hooks.json             # SessionStart → scripts/session-start.sh
├── scripts/session-start.sh     # once-per-day greeting logic
├── docs/plans/                  # this design + implementation plan
└── README.md                    # install, usage, unofficial-status disclaimer
```

`research/` (exam guide PDFs, YouTube transcripts, digests, prior-art clone) is **gitignored** — one PDF copy is marked "Confidential Need to Know" and the prior-art repo is unlicensed; neither may be published.

## Quiz skill (main loop)

Triggers: natural language ("Help me prepare for the Claude Certification exam", "quiz me on MCP") via skill description, or `/claude-cert-prep:quiz`.

1. **Load state** from `${CLAUDE_PLUGIN_DATA}` (`progress.md`, `history.md`); first run → 30-second orientation + create files.
2. **Pick topic**: weight = official domain weight (27/18/20/20/15) × need score (unseen ≫ low-accuracy ≫ least-recent). User can override by naming a domain/topic.
3. **Teach**: ~300-word lesson from `content/topics/<id>.md` — key facts, exam traps, related official scenario.
4. **Drill**: 5 MCQs one at a time via AskUserQuestion (4 options, exam style). Prefer unasked bank questions for the topic; generate fresh variations if <5 remain, following the distractor-archetype style guide embedded in the skill. Immediate verdict + why-wrong-options-are-wrong explanation after each.
5. **Record**: append to progress files; mini-summary; offer next topic / switch / stop.

One topic ≈ 5–8 min.

## Progress tracking

Files in `${CLAUDE_PLUGIN_DATA}`:
- **`progress.md`** — header (total answered, overall accuracy, streak, last-greeted date) + one table row per task statement: topic ID, domain, times seen, asked, correct, accuracy, last studied.
- **`history.md`** — append-only session log: date, topic, question IDs, user answer, right/wrong; mock-exam entries tagged `exam-mode`.

**Progress skill** ("how am I doing?" / `/claude-cert-prep:progress`):
- Readiness estimate: weighted per-domain accuracy → projected 100–1,000 scaled score vs. 720 pass line; "not enough data" caveat under ~10 questions/domain
- Text bar chart: per-domain accuracy vs. exam weight
- Coverage map: untouched / seen / strong (≥80%) across 30 topics
- Recommendation: next 2–3 topics and why
- Practice vs. exam-mode stats reported separately

**Mock-exam skill**: 60 questions in exam proportions (16/11/12/12/9 by domain), 4-of-6 scenario framing, optional 120-min timing note, scaled score at the end, entries tagged exam-mode.

## Greeting hook

`hooks/hooks.json` → SessionStart → `scripts/session-start.sh`:
- Reads last-greeted date from `${CLAUDE_PLUGIN_DATA}/last-greeted`
- Same day → exit 0 silently; else stamp today, emit `hookSpecificOutput.additionalContext` instructing Claude to ask "Would you like to work on becoming Claude Certified today?" plus one personalized line from `progress.md` (e.g. weakest domain, unseen count)
- Decline → normal session; quiet until tomorrow

## Question bank (build-time content)

~150 questions ≈ 5 per task statement, proportioned 27/18/20/20/15. Ground truth: the 30 official "Knowledge of / Skills in" task statements (research/exam-blueprint.md + research/notes/domains-2-5-task-statements.md). Style: the 6 official scenarios + distractor archetypes documented in transcript digests. **All questions written fresh — reconstructed/prior-art questions are style references only (licensing).** Format per question: unique ID, topic tag, scenario framing, stem, options A–D, answer, explanation. Review pass validates each against its task statement.

## Testing & rollout

1. Local: add repo as local marketplace, `/plugin install`, smoke-test fresh-install orientation, quiz round, progress report, hook first/second-session behavior, bank-exhaustion → generation
2. Publish: GitHub repo with README (install instructions, unofficial/not-affiliated-with-Anthropic disclaimer)
3. Future-proofing: content keyed by exam track (CCA-F now; Anthropic announced seller/architect/developer tracks for later 2026)

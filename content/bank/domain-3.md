# Domain 3: Claude Code Configuration & Workflows — Question Bank

### Q d3-01-q01
topic: d3-01
scenario: Code Generation with Claude Code
**Stem:** A senior engineer added a rule — "all data access must go through the repository layer, never raw SQL in controllers" — and Claude Code follows it flawlessly on her laptop. Every other developer on the team reports that Claude generates raw SQL in controllers anyway. What should she do?
- A) Reword the rule with stronger, more explicit language so Claude weighs it more heavily
- B) Move the rule from her `~/.claude/CLAUDE.md` into the project's root CLAUDE.md and commit it
- C) Ask each teammate to run `/memory` at the start of every session to reload instructions
- D) Convert the rule into a slash command that teammates invoke before generating code
**Answer:** B
**Explanation:** The symptom — works for one developer, ignored everywhere else — means the rule lives at user level, which never enters version control; committing it at project level ships it with every clone. A is wrong because the root cause is placement, not phrasing. C is wrong because `/memory` only shows what is loaded; it cannot load a file that was never in the repo. D is wrong because a slash command is an on-demand prompt, not a standing convention, and still would not exist in teammates' clones unless committed anyway.

### Q d3-01-q02
topic: d3-01
scenario: Code Generation with Claude Code
**Stem:** A developer wants Claude Code to always answer tersely and follow his personal commit-message style across every repository he works in — but he must not impose these quirks on the twelve other engineers sharing those repositories. Where do these instructions belong?
- A) In each repository's `.claude/CLAUDE.md`, since that directory is for configuration
- B) In a `.claude/rules/` file with a glob pattern matching all files
- C) In each repository's root CLAUDE.md, with the file added to `.gitignore`
- D) In `~/.claude/CLAUDE.md` in his home directory
**Answer:** D
**Explanation:** User-level `~/.claude/CLAUDE.md` applies to every project on his machine and is never committed, so teammates are untouched — exactly the scoping he needs. A is wrong because `.claude/CLAUDE.md` is project-level and version-controlled, pushing his quirks onto the team. B is wrong because path rules scope by file pattern within a project, not by person, and would also be committed. C is wrong because gitignoring the canonical project memory file would fight teammates who need a real shared CLAUDE.md at that path.

### Q d3-01-q03
topic: d3-01
scenario: Claude Code for Continuous Integration
**Stem:** A platform team runs Claude Code in CI for review and test generation. Their project CLAUDE.md has grown to 1,400 lines covering database conventions, API security, frontend styling, and release procedures, and every automated run pays the token cost of the entire file. How should they restructure it?
- A) Keep the root CLAUDE.md lean and split topics into files under `.claude/rules/`
- B) Move the entire contents into a skill so it loads on demand instead of at session start
- C) Copy the relevant sections into a directory-level CLAUDE.md inside every folder they apply to
- D) Delete everything except the ten most important rules and rely on PR review to catch the rest
**Answer:** A
**Explanation:** The graded remedy for a monolithic CLAUDE.md is a lean root file plus `@import` and focused `.claude/rules/` files, so each run carries only what applies. B is wrong because team-wide standards must be reliably active, and burying all of them in one on-demand skill means they may never load. C is wrong because duplicating sections across directories multiplies maintenance without reducing what loads. D is wrong because it discards working conventions instead of reorganizing them — the problem is structure, not the rules' existence.

### Q d3-01-q04
topic: d3-01
scenario: Code Generation with Claude Code
**Stem:** After a repo reorganization, Claude Code starts generating code that violates conventions the team is certain they wrote down somewhere. Before editing any configuration, a developer wants to see exactly which memory files are active in the current session. What should she run?
- A) `/config`, which lists all active configuration sources
- B) A grep across the repository for every file named CLAUDE.md
- C) The `/memory` command, which shows which memory files are loaded
- D) A fresh session with a verbose flag to print instructions as they load
**Answer:** C
**Explanation:** `/memory` is the diagnostic for configuration drift — it shows precisely which memory files the current session loaded, replacing guesswork. A is wrong because `/config` deals with settings, not which CLAUDE.md content is active. B is wrong because grepping finds files on disk, not which ones the session actually loaded (a user-level file would not even be in the repo). D is wrong because restarting with extra flags is speculation when a purpose-built inspection command exists.

### Q d3-01-q05
topic: d3-01
scenario: Claude Code for Continuous Integration
**Stem:** A team adopts a new standard — every SQL migration must include a tested rollback — that must be active in every session for every engineer and every CI run. Their root CLAUDE.md is already large, and the tech lead is wary of growing it further. What is the best placement?
- A) Each engineer's `~/.claude/CLAUDE.md`, with the standard documented in the onboarding wiki so new hires copy it
- B) A focused database-conventions file under `.claude/rules/`, committed to the repo and referenced from the project CLAUDE.md
- C) A `.claude/skills/` skill that engineers invoke whenever they write a migration
- D) Appended to the root CLAUDE.md, since splitting files risks the rule being missed
**Answer:** B
**Explanation:** A committed, focused rules file keeps the root lean while the convention still ships to every clone and CI run — modular organization is exactly for this. A is wrong because user-level files never reach version control and depend on humans remembering to copy them. C is wrong because a skill loads only when invoked, and a standard that must always hold cannot depend on someone remembering to invoke it. D works but trades away the modular structure the team needs as the file keeps growing — the always-loaded guarantee does not require a monolith.

### Q d3-02-q06
topic: d3-02
scenario: Code Generation with Claude Code
**Stem:** A team lead writes a `/scaffold-endpoint` prompt that generates API endpoints following the team's controller, validation, and test layout. She wants every developer to have it automatically the moment they clone the repository. Where should the command live?
- A) A markdown file in the project's `.claude/commands/` directory, committed to version control
- B) A markdown file in `~/.claude/commands/`, with setup docs telling teammates to copy it
- C) A section in the project CLAUDE.md describing the scaffolding steps for Claude to follow
- D) A folder in her home directory's skills path so it loads on demand for everyone
**Answer:** A
**Explanation:** Project-scoped commands in `.claude/commands/` travel through version control, so every clone gets `/scaffold-endpoint` with zero setup. B is wrong because the home directory is user-scoped — teammates only get it if they manually copy it, which is exactly what she wants to avoid. C is wrong because CLAUDE.md prose loads every session and is not an invocable command. D is wrong because anything under her home directory stays on her machine regardless of how it loads.

### Q d3-02-q07
topic: d3-02
scenario: Developer Productivity with Claude
**Stem:** A team ships a `/security-audit` skill that inspects code and reports vulnerabilities. During a demo it "helpfully" rewrote a vulnerable function while auditing it, alarming the security team, who require that audits can never modify the codebase. What is the correct fix?
- A) Add "you are strictly read-only; never modify files" to the top of SKILL.md
- B) Require developers to run the skill only inside plan mode
- C) Set `allowed-tools` in the SKILL.md frontmatter to permit only read operations
- D) Set `context: fork` so the skill's changes happen in an isolated context
**Answer:** C
**Explanation:** `allowed-tools` is a structural restriction — a skill without write tools cannot modify files no matter how it reasons, which is the guarantee the security team asked for. A is wrong because prompt instructions are probabilistic; the demo already showed instructions being overridden by helpfulness. B is wrong because it depends on every developer remembering a manual step rather than enforcing the constraint in the skill itself. D is wrong because `context: fork` isolates verbose output from the main conversation; it does not remove the ability to write files.

### Q d3-02-q08
topic: d3-02
scenario: Developer Productivity with Claude
**Stem:** A `/deps-report` skill crawls lockfiles, reads dozens of manifests, and greps usage sites before producing a one-page summary. Developers complain that after running it, the main conversation is so flooded with file dumps and search output that Claude loses track of the task they were working on. What configuration change fixes this?
- A) Add "summarize your findings concisely" instructions to the skill's markdown body
- B) Tell developers to run `/compact` immediately after the skill finishes
- C) Move the skill's instructions into CLAUDE.md so they are loaded once at session start
- D) Set `context: fork` in the skill's SKILL.md frontmatter
**Answer:** D
**Explanation:** `context: fork` is the structural fix — the messy reads and greps happen in a background context and only the final report enters the main conversation, so the primary context is never polluted. A is wrong because the final summary was already concise; the problem is the intermediate exploration output, which instructions do not remove from context. B is wrong because compacting after the fact recovers space but has already degraded the session and adds a manual step. C is wrong because where the instructions load has nothing to do with where the skill's runtime output lands.

### Q d3-02-q09
topic: d3-02
scenario: Code Generation with Claude Code
**Stem:** A team's `/migrate-schema` skill needs a target database name and a migration direction, but developers keep invoking it bare, forcing a round of clarifying questions before any work starts. Which frontmatter option addresses this directly?
- A) `context: fork`, so the clarification happens outside the main conversation
- B) `argument-hint`, which documents the expected parameters and prompts for missing ones
- C) `allowed-tools`, restricting the skill until arguments are supplied
- D) A CLAUDE.md rule stating the default database and direction
**Answer:** B
**Explanation:** `argument-hint` exists precisely for this — it documents what the skill expects and prompts the developer for required arguments they forgot to supply. A is wrong because forking the context changes where output goes, not whether arguments arrive. C is wrong because `allowed-tools` governs which tools the skill may use, not its invocation parameters. D is wrong because silently assuming a default database for schema migrations papers over missing input on a destructive operation rather than eliciting it.

### Q d3-02-q10
topic: d3-02
scenario: Developer Productivity with Claude
**Stem:** A team's CLAUDE.md contains a 300-line procedure for their quarterly license-compliance sweep. It is executed four times a year, yet every session all year pays its token cost, and developers say unrelated sessions have started referencing license rules. What is the right restructuring?
- A) Move the procedure into a skill under `.claude/skills/`
- B) Keep it in CLAUDE.md but compress the wording to reduce its token footprint
- C) Move it to a `.claude/rules/` file with a `paths` glob so it loads conditionally
- D) Move it to the team lead's `~/.claude/commands/` since only they run the sweep
**Answer:** A
**Explanation:** The decision rule is CLAUDE.md for always-loaded universal standards, skills for occasional workflows — a quarterly procedure is the textbook on-demand case. B is wrong because compressing a rarely-relevant procedure still charges every session for content that almost never applies. C is wrong because path rules key on file types being edited, and a compliance sweep is a workflow, not a file-type convention. D is wrong because burying a team procedure in one person's home directory makes it invisible to the team and lost when they leave.

### Q d3-03-q11
topic: d3-03
scenario: Code Generation with Claude Code
**Stem:** A product team maintains distinct conventions for React components, API handlers, and database models. Test files sit alongside the code they cover in nearly every directory of the repository. How should the team wire up these conventions so each applies only to the right files?
- A) Place a directory-level CLAUDE.md in each folder describing that folder's conventions
- B) Put all four convention sets in the root CLAUDE.md so nothing is ever missed
- C) Create one skill per convention set for developers to invoke as needed
- D) Create rule files in `.claude/rules/`, each with YAML frontmatter glob patterns matching its file type
**Answer:** D
**Explanation:** Conventions here are keyed to file type, not location — glob-pattern `paths` frontmatter loads each rule file exactly when a matching file is edited, and one test rule covers colocated tests everywhere. A is wrong because tests living in nearly every directory would force the same CLAUDE.md to be duplicated dozens of times. B is wrong because always loading all four sets wastes tokens and invites conventions bleeding into the wrong file types. C is wrong because conventions must apply automatically during edits, not wait for a developer to remember an invocation.

### Q d3-03-q12
topic: d3-03
scenario: Developer Productivity with Claude
**Stem:** A developer is writing a rule file in `.claude/rules/` that should activate only when Claude Code is editing Terraform files, and stay out of context the rest of the time. What mechanism controls this conditional activation?
- A) An `allowed-tools` entry in the rule file restricting it to Terraform operations
- B) An `@import` statement in CLAUDE.md wrapped in a conditional expression
- C) A `paths` field in the rule file's YAML frontmatter containing glob patterns like `**/*.tf`
- D) Placing the rule file inside the infrastructure directory so proximity scopes it
**Answer:** C
**Explanation:** Rule files support a frontmatter `paths` field of glob patterns, and the file loads only when edited files match — that is the conditional-loading mechanism. A is wrong because `allowed-tools` is skill frontmatter governing tool access, not rule activation. B is wrong because `@import` includes files unconditionally; there is no conditional expression syntax around it. D is wrong because rule files belong in `.claude/rules/` and scope by pattern — moving the file into a code directory confuses pattern scoping with location scoping.

### Q d3-03-q13
topic: d3-03
scenario: Developer Productivity with Claude
**Stem:** Two engineers are debating configuration scoping. One claims a directory-level CLAUDE.md and a `.claude/rules/` file with `paths` frontmatter are interchangeable — both just "limit where conventions apply" — so the team should pick whichever feels tidier. What is the actual distinction that decides which mechanism fits a given convention?
- A) Rule files are evaluated before the session starts, so they load faster than directory files
- B) Directory CLAUDE.md files stay on one developer's machine, while rule files are committed and shared with the whole team
- C) A rule file may carry only a single glob pattern, so any convention spanning several file types requires a directory CLAUDE.md instead
- D) A directory CLAUDE.md scopes by location — its folder — while `paths` globs scope by file pattern wherever matching files live
**Answer:** D
**Explanation:** The two mechanisms scope on different dimensions: a directory-level CLAUDE.md covers everything under its folder, while frontmatter `paths` globs activate a rule for matching file types anywhere in the repository — so globs win when a file type is spread across directories, and a directory file fits when conventions are genuinely location-bound. A is wrong because no pre-session glob evaluation exists; load speed is an invented differentiator. B is wrong because both mechanisms live in the repository and travel through version control — neither is user-scoped. C is wrong because the `paths` field holds a list of glob patterns; a one-glob limit is a made-up restriction.

### Q d3-03-q14
topic: d3-03
scenario: Code Generation with Claude Code
**Stem:** Developers notice Claude Code applying the team's React styling conventions — component naming, CSS module patterns — while editing SQL migration scripts, occasionally producing bizarre suggestions. All conventions currently live in one always-loaded file. What is the graded fix?
- A) Add "these rules apply only to React files" preambles to each convention section
- B) Split the conventions into `.claude/rules/` files scoped by frontmatter glob patterns
- C) Move frontend and database code into separate repositories with separate CLAUDE.md files
- D) Have developers enter plan mode before editing migrations so conventions are reviewed first
**Answer:** B
**Explanation:** Cross-contamination is the known failure of always-loaded conventions; path-scoped rules make styling rules simply absent while editing SQL, which no amount of instruction weighting matches. A is wrong because the irrelevant content still occupies context and prose disclaimers are followed only probabilistically. C is wrong because splitting repositories is a massive structural cost for a problem conditional loading solves in-place. D is wrong because plan mode governs when edits happen, not which conventions load into context.

### Q d3-03-q15
topic: d3-03
scenario: Developer Productivity with Claude
**Stem:** In a monorepo, the `packages/mobile/` package has conventions that apply to everything inside that one folder, while `*.test.ts` files scattered across all packages share a separate set of testing conventions. Which combination scopes both correctly?
- A) Two `.claude/skills/` entries, one per convention set, invoked when relevant
- B) Directory-level CLAUDE.md files copied into every package, each containing both the mobile and testing convention sets
- C) A CLAUDE.md inside `packages/mobile/` plus a `.claude/rules/` file with a `**/*.test.ts` glob
- D) Both sets in the root CLAUDE.md, since the root reaches every file anyway
**Answer:** C
**Explanation:** The two convention sets scope on different dimensions — location and file type — so each gets the matching mechanism: a directory CLAUDE.md scopes by folder, a `paths` glob scopes by pattern. A is wrong because standing conventions should load automatically, not wait to be invoked as workflows. B is wrong because copying mobile conventions into non-mobile packages misapplies them and duplicates the test rules everywhere. D is wrong because always loading both sets spends tokens on rules irrelevant to most edits and invites cross-contamination.

### Q d3-04-q16
topic: d3-04
scenario: Code Generation with Claude Code
**Stem:** An architect asks Claude Code to break a monolithic order-processing service into three microservices. The work spans dozens of files, the service boundaries are debatable, and hidden coupling through shared database tables is suspected. How should the session begin?
- A) Direct execution, extracting one service at a time and fixing coupling as it surfaces
- B) Direct execution first, switching into plan mode if the work turns out to be complicated
- C) Spawning parallel sub-agents immediately, one per candidate microservice
- D) Plan mode, mapping dependencies before presenting a design for approval
**Answer:** D
**Explanation:** Every stated signal — dozens of files, debatable boundaries, suspected hidden coupling — is a plan-mode signal: explore safely, understand dependencies, and commit to a design before edits land. A is wrong because editing before mapping the coupling is how shared-table surprises break extracted services midway. B is wrong because the complexity is already stated in the scenario, not hypothetical — waiting to discover it is the classic trap. C is wrong because parallelizing implementation before service boundaries are even decided multiplies rework rather than reducing it.

### Q d3-04-q17
topic: d3-04
scenario: Developer Productivity with Claude
**Stem:** A stack trace pinpoints a crash to a missing null check on one parameter of one function. The fix is a single guard clause with an early return, and the developer wants it done between meetings. A teammate insists all changes should start in plan mode "as a best practice." Who is right, and why?
- A) The teammate — planning first is always safer regardless of task size
- B) The developer — a well-scoped single-file fix should be executed directly
- C) Neither — the Explore sub-agent should first survey the codebase for similar missing checks
- D) The teammate — but a lightweight written design doc can substitute for plan mode
**Answer:** B
**Explanation:** Adding a single validation check is the official example of a direct-execution task; the blast radius is minimal, the diagnosis is already in hand, and over-planning trivial work is its own mistake. A is wrong because forcing plan mode onto contained fixes wastes effort — mode selection follows stated scale, not blanket policy. C is wrong because a codebase-wide survey expands a two-line fix into an open-ended project nobody asked for. D is wrong because a design document for a guard clause is over-planning under a different name.

### Q d3-04-q18
topic: d3-04
scenario: Developer Productivity with Claude
**Stem:** While investigating a payment-flow redesign in plan mode, Claude runs waves of greps and reads dozens of files, and the developer notices the session is now dominated by raw search output and dead-end file dumps — the architectural discussion is getting crowded out. What is the right mechanism to fix this?
- A) Delegate the discovery work to the Explore sub-agent
- B) Run `/compact` after each wave of searches to reclaim context space
- C) Abandon plan mode and start implementing, since exploration is clearly too expensive
- D) Restart the session and paste in only the files known to matter
**Answer:** A
**Explanation:** The Explore sub-agent exists for exactly this — noisy discovery runs in an isolated context and the main session receives only distilled findings, preserving room for the architectural decisions. B is wrong because repeatedly compacting mid-investigation risks losing nuance and treats the flood after it arrives instead of preventing it. C is wrong because the redesign still needs the investigation; skipping it trades context pressure for uninformed edits. D is wrong because "files known to matter" is precisely what the investigation is supposed to determine.

### Q d3-04-q19
topic: d3-04
scenario: Code Generation with Claude Code
**Stem:** A team used plan mode to investigate a cross-cutting logging overhaul, and the resulting design was reviewed and approved. One engineer argues the implementation must also happen in plan mode "to stay consistent"; another says plan mode was wasted since they will execute directly anyway. What is the graded workflow?
- A) Remain in plan mode through implementation so every edit gets pre-approval
- B) The second engineer is right — the investigation should have been direct execution from the start
- C) Use plan mode for investigation and design approval, then switch to direct execution to implement the approved plan
- D) Re-enter plan mode before each file is modified to re-validate the design
**Answer:** C
**Explanation:** The modes combine: plan mode buys safe exploration and an approved design, and direct execution then implements it — they are phases of one workflow, not rivals. A is wrong because plan mode's purpose is deciding what to change; once the design is approved, gating every edit adds friction without new information. B is wrong because a cross-cutting overhaul with review-worthy design decisions is exactly what plan mode is for. D is wrong because re-planning per file discards the approved design's value and turns implementation into ceremony.

### Q d3-04-q20
topic: d3-04
scenario: Code Generation with Claude Code
**Stem:** Four tasks land in a team's queue. Based on the signals stated in each, which one most clearly warrants starting in plan mode?
- A) Correct a misspelled word in a user-facing error message flagged during this morning's localization review
- B) Add a bounds check to the single function named in yesterday's crash report stack trace
- C) Rename a poorly named local variable inside a single utility function to something more descriptive
- D) Migrate auth from server-side sessions to JWTs across middleware, API routes, and two services
**Answer:** D
**Explanation:** The migration carries every plan-mode signal — architectural implications, many files, cross-service impact, and multiple valid approaches to token handling — so exploration and an approved design come first. A is wrong because a copy fix is the definition of a contained direct-execution change. B is wrong because a diagnosed one-function guard is the official style of example for direct execution. C is wrong because a local rename has effectively zero blast radius and gains nothing from a planning phase.

### Q d3-05-q21
topic: d3-05
scenario: Code Generation with Claude Code
**Stem:** A developer needs Claude Code to convert legacy log lines into a structured event format. She has written three paragraphs describing the field mappings, yet each generation run interprets the rules slightly differently — timestamps formatted one way on Monday, another on Tuesday. What change most reliably fixes the inconsistency?
- A) Expand the prose into a longer, more precise specification covering every field mapping and timestamp variant individually
- B) Repeat the formatting rules in CLAUDE.md so they load on every session
- C) Replace most of the prose with a few concrete input/output example pairs of real log lines
- D) Ask Claude to interview her about the requirements before converting anything
**Answer:** C
**Explanation:** Worked example pairs are the most effective way to communicate an expected transformation — an example pins the pattern down where prose gets reinterpreted on every run. A is wrong because longer descriptions of formatting rules are exactly the input that keeps drifting; more prose amplifies the failure mode. B is wrong because relocating ambiguous prose changes where it loads, not how it is interpreted. D is wrong because the interview surfaces unknown requirements — here the requirement is known and merely being communicated poorly.

### Q d3-05-q22
topic: d3-05
scenario: Developer Productivity with Claude
**Stem:** A developer has spent an hour in a loop: Claude produces a rate limiter, the developer replies "still not working right," Claude adjusts something, and the cycle repeats without converging. What restructuring of the iteration gives the fastest convergence?
- A) Write a test suite first, then iterate by sharing the specific failing assertions each cycle
- B) Start a fresh session for each attempt so earlier failed reasoning stops contaminating the context
- C) Collect every complaint from the hour into one comprehensive message describing all the ways it is wrong
- D) Switch to plan mode so the limiter design is approved before another implementation attempt
**Answer:** A
**Explanation:** "Still not working right" is unactionable; test-driven iteration turns each cycle into a concrete failing assertion Claude can target, and the failure count measurably narrows the gap. B is wrong because a fresh session with the same vague feedback reproduces the same loop from scratch. C is wrong because a batch of general complaints is still general — batching helps interacting issues, not vague ones. D is wrong because the problem stated is feedback quality during iteration, not a missing design phase.

### Q d3-05-q23
topic: d3-05
scenario: Developer Productivity with Claude
**Stem:** Every time Claude finishes generating a caching layer, the developer realizes something he never specified — first invalidation timing, then behavior under concurrent writes, then memory ceilings — and each omission costs a rebuild. Which technique attacks this failure mode directly?
- A) Write a much longer up-front specification attempting to cover every contingency
- B) Instruct Claude to interview him about the task before building anything
- C) Provide input/output example pairs demonstrating correct cache behavior
- D) Write the test suite first and let its failures drive the implementation
**Answer:** B
**Explanation:** The recurring failure is unstated requirements discovered after the build; the interview pattern flips the dynamic so Claude surfaces those design considerations — exactly things like cache invalidation — before code exists. A is wrong because the developer has already proven he cannot enumerate the contingencies alone; hoping a longer spec is complete repeats the failure. C is wrong because examples communicate a known transformation, and here the requirements themselves are unknown. D is wrong because tests can only encode requirements someone has already thought of — the gap is upstream of testing.

### Q d3-05-q24
topic: d3-05
scenario: Code Generation with Claude Code
**Stem:** A developer is iterating on a report generator with three open bugs: the pagination fix changes how rows are grouped, the grouping logic drives the subtotal math, and the subtotals feed the page-break positions. Twice already, fixing one bug has silently regressed another. How should the next round of feedback be delivered?
- A) One bug per message, ordered by severity, verifying each fix before reporting the next
- B) Each bug in its own fresh session so the fixes cannot interfere
- C) Describe the three bugs briefly and let Claude choose which to address first
- D) One detailed message covering all three bugs and how they interact, asking for a holistic fix
**Answer:** D
**Explanation:** These issues interact — each fix perturbs the others — so they belong in a single detailed message that lets Claude resolve the pagination-grouping-subtotal system holistically instead of playing whack-a-mole. A is wrong because sequential fixes to coupled behavior are precisely what has been causing the regressions. B is wrong because separate sessions maximize isolation when the bugs need to be reasoned about together. C is wrong because ordering is not the problem; any one-at-a-time treatment of interacting issues reproduces the regression cycle.

### Q d3-05-q25
topic: d3-05
scenario: Developer Productivity with Claude
**Stem:** After reviewing generated code, a developer has five findings: a query-batching change and a cache-key change that clearly affect each other, plus three unrelated cosmetic issues (a typo, an unused import, a misnamed constant). What is the most effective way to feed these back?
- A) Send all five findings in a single exhaustive message with no indication of which issues are related, and ask for one combined fix
- B) All five one at a time, smallest first, to keep each diff reviewable
- C) The two interacting findings together in one detailed message; the cosmetic issues sequentially afterward
- D) A fresh session per finding to guarantee clean context for each fix
**Answer:** C
**Explanation:** The batching rule follows the interaction structure: coupled issues go together so the fix is holistic, while fully independent issues can safely be handled sequentially. A is wrong because dumping independent trivia into the same undifferentiated message as the coupled changes dilutes the holistic reasoning the interacting pair requires — batching follows interaction structure, and hiding which findings are related invites a scattered fix that regresses the coupled pair. B is wrong because splitting the two interacting changes is the whack-a-mole pattern where each fix regresses the other. D is wrong because five sessions add heavy overhead and still separate the two findings that must be reasoned about jointly.

### Q d3-06-q26
topic: d3-06
scenario: Claude Code for Continuous Integration
**Stem:** A team adds a Claude Code review step to their merge pipeline. In local terminals the same invocation works perfectly, but in CI the job sits idle until the 60-minute runner timeout kills it, producing no output at all. What is the fix?
- A) Export a headless environment variable in the job so Claude detects the CI context
- B) Invoke it as `claude -p "<review prompt>"` so it runs non-interactively: process, print, exit
- C) Redirect a file of pre-written confirmations into the process via stdin
- D) Add the `--batch` flag so the run executes without prompting
**Answer:** B
**Explanation:** Claude Code is interactive by default and a CI runner has no keyboard, so it hangs awaiting input; the `-p`/`--print` flag is the non-interactive mode built for pipelines. A is wrong because no headless environment variable exists — it is an invented mechanism. C is wrong because stdin redirection is not the supported headless path and cannot anticipate an interactive session's prompts. D is wrong because there is no `--batch` flag; spotting the made-up option eliminates it.

### Q d3-06-q27
topic: d3-06
scenario: Claude Code for Continuous Integration
**Stem:** A pipeline runs Claude Code review and must do two things programmatically: post each finding as a PR comment with file, line, and severity, and fail the build only when a finding's category is "security." The current prose output defeats both. What should the invocation add?
- A) A parsing script with regular expressions tuned to Claude's typical prose layout
- B) A prompt instruction: "Respond only with a JSON array of findings, no other text"
- C) A second Claude call that reads the prose and re-emits it as JSON
- D) `--output-format json` plus `--json-schema` to enforce a findings structure
**Answer:** D
**Explanation:** The supported mechanism for machine-parseable CI output is `--output-format json` plus `--json-schema` to enforce the structure, letting the pipeline post comments and gate on the severity field reliably. A is wrong because regex over free prose breaks the first time phrasing shifts — the pipeline cannot parse prose dependably. B is wrong because a prompt request for JSON is probabilistic; one chatty preamble breaks the build step. C is wrong because a second model call adds cost and another unreliable prose-to-structure hop when a flag does it deterministically.

### Q d3-06-q28
topic: d3-06
scenario: Claude Code for Continuous Integration
**Stem:** A pipeline stage has Claude Code generate a feature implementation and then, in the same session, immediately review its own diff. Reviews come back glowing, yet human reviewers keep finding real defects the automated pass approved. What is the structural cause and fix?
- A) The session is biased toward validating its own code; review in a fresh, independent instance
- B) The review prompt is too polite; instruct the same session to adopt a hostile senior-reviewer persona
- C) The diff lacks context; re-send the full file contents to the same session before it reviews
- D) The review runs too soon; add a delay stage between generation and review
**Answer:** A
**Explanation:** This is self-review bias — a session that just wrote the code is grading its own homework and defends its own reasoning; context isolation via a fresh independent instance is the graded fix. B is wrong because persona instructions do not remove the underlying reasoning that biases the judgment. C is wrong because the session already has maximal context — that is the problem, not the deficiency. D is wrong because elapsed pipeline time changes nothing about what remains in the session's context.

### Q d3-06-q29
topic: d3-06
scenario: Claude Code for Continuous Integration
**Stem:** An automated reviewer runs on every push to a PR. Developers complain that after they fix the flagged issues and push, the next run re-posts the same findings alongside any new ones, and PRs now carry three copies of every resolved comment. What should the re-run include?
- A) Nothing extra — each run should be a completely clean-slate review for maximum independence
- B) A post-processing script that string-matches new comments against old ones and drops duplicates
- C) The prior review's findings in the run's context, so Claude reports only issues not already raised
- D) Only the lines changed in the newest commit, ignoring the rest of the diff
**Answer:** C
**Explanation:** The graded pattern for re-reviews is to include prior findings in context so the run reports only new issues instead of repeating resolved ones. A is wrong because independence matters relative to the code-writing session, not relative to earlier review findings — clean-slate re-runs are the cause of the flood. B works superficially but string-matching rephrased findings is brittle and treats the symptom downstream of the fix. D is wrong because narrowing to the last commit misses issues introduced by the interaction of the new commit with earlier changes.

### Q d3-06-q30
topic: d3-06
scenario: Claude Code for Continuous Integration
**Stem:** A CI stage generates unit tests for changed modules, but the output ignores the team's fixture and naming standards and keeps re-testing paths the existing suite already covers. The team wants better tests without hand-tuning the pipeline prompt before every run. What is the durable fix?
- A) Expand the `-p` prompt in the pipeline YAML to restate the testing standards on each invocation
- B) Document the standards in the committed CLAUDE.md and provide the existing test files in context
- C) Set a headless environment variable that points Claude at the team's testing guide
- D) Have a developer run the generation interactively each release so standards can be enforced by review
**Answer:** B
**Explanation:** A committed CLAUDE.md carries project standards into headless runs automatically, and supplying existing tests in context is the stated remedy for duplicated coverage — both fixes live in the repo, not the prompt. A works today but embeds a second, drifting copy of the standards in pipeline YAML instead of the shared file every session already reads. C is wrong because no such environment variable exists — an invented mechanism. D is wrong because reintroducing an interactive human step abandons the automation the CI stage exists to provide.

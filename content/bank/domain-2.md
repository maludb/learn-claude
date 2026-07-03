# Domain 2: Tool Design & MCP Integration — Question Bank

### Q d2-01-q01
topic: d2-01
scenario: Customer Support Resolution Agent
**Stem:** Your support agent exposes `get_customer` and `lookup_order`, each carrying a one-line description ("Retrieves customer information" / "Retrieves order information"). In production, about a third of order-status questions trigger `get_customer` first, wasting a turn before the agent recovers. What is the best first step to fix the misrouting?
- A) Add few-shot examples of correct tool calls to the system prompt so the model learns the routing pattern
- B) Rewrite both descriptions to add input formats, example queries, and a boundary statement naming the sibling tool
- C) Merge the two tools into a single `customer_data` tool so there is no routing decision to get wrong
- D) Insert a lightweight classifier step that inspects the user question and dispatches to the correct tool programmatically
**Answer:** B
**Explanation:** Tool selection is driven entirely by name, description, and schema, so enriching the descriptions — including a boundary line like "for a specific purchase, use lookup_order; this tool holds no order data" — is the low-effort, root-cause fix. A is over-engineering that patches symptoms in the prompt instead of fixing the interface. C replaces two focused tools with a generic multi-purpose one, the opposite of good tool design. D adds routing machinery the model does not need once the descriptions disambiguate the tools.

### Q d2-01-q02
topic: d2-01
scenario: Multi-Agent Research System
**Stem:** In your research system, the analysis subagent holds `analyze_content` and `analyze_document`. You have already expanded both descriptions with input formats, examples, and boundary statements, yet the subagent still picks between them close to randomly. What should you do next?
- A) Add another paragraph of edge cases to each description until the overlap disappears
- B) Set temperature to 0 for the analysis subagent so selection becomes deterministic
- C) Instruct the coordinator to double-check which analysis tool the subagent chose and re-delegate on a miss
- D) Rename the tools to functionally distinct names, e.g. `summarize_webpage` and `extract_pdf_findings`
**Answer:** D
**Explanation:** Renaming is the next rung on the remediation ladder when enriched descriptions cannot overcome near-identical names — names like analyze_content vs analyze_document stay a coin flip no matter how the descriptions read. A has been exhausted; more prose cannot separate names that sit this close. B changes sampling, not the semantic overlap causing the confusion. C adds a supervision loop that burns turns instead of fixing the interface defect.

### Q d2-01-q03
topic: d2-01
scenario: Developer Productivity with Claude
**Stem:** A teammate building an Agent SDK productivity assistant asks how Claude actually decides which of the registered MCP tools to call, wondering whether the SDK maintains a hidden routing index. What information does the model use to select a tool?
- A) Only each tool's name, description, and input schema
- B) The name and description, plus an embedding-similarity index the SDK builds over past successful calls
- C) The description plus telemetry about which tools succeeded most often in earlier turns of the session
- D) A server-side router that pre-filters the tool list to the top candidates before the model sees them
**Answer:** A
**Explanation:** There is no hidden routing layer; the tool definition (name, description, input schema) is the entire interface the model selects from, which is why the exam treats misrouting as a definition defect. B invents an embedding index that does not exist in the selection path. C describes telemetry the model never receives as a selection input. D describes pre-filtering machinery that is not part of how tools are presented to the model.

### Q d2-01-q04
topic: d2-01
scenario: Customer Support Resolution Agent
**Stem:** Your support agent has a well-described internal `search_kb` tool and a `web_search` tool with a clear boundary statement, yet it keeps calling `web_search` for questions the knowledge base answers. You notice the system prompt says "always verify answers against external documentation before responding." What is the right fix?
- A) Expand the `search_kb` description further, adding more example queries about internal policies
- B) Remove the `web_search` tool entirely so the agent has no wrong option to choose
- C) Revise the system prompt's keyword-sensitive instruction so it no longer steers the agent toward the web tool
- D) Force `search_kb` via tool_choice on every single turn so the `web_search` tool can never be selected ahead of it
**Answer:** C
**Explanation:** Keyword-sensitive prompt instructions can override well-written descriptions — "external documentation" pushes the model toward web search — so prompts and tool descriptions must be audited as a pair. A polishes descriptions that are already good; the collision lives in the prompt. B removes a tool the agent legitimately needs for genuinely external questions. D is a blunt structural override that breaks the turns where web search is actually correct.

### Q d2-01-q05
topic: d2-01
scenario: Multi-Agent Research System
**Stem:** Your research system's search subagent uses one `fetch_data` tool that accepts a free-form "request" string and internally hits web search, an academic index, or an internal archive depending on keywords. Even after you enriched its description substantially, the subagent frequently gets the wrong backend and malformed results. Which change best addresses the root cause?
- A) Document the keyword-to-backend mapping exhaustively in the description so the model can compose the right request strings
- B) Split `fetch_data` into three purpose-specific tools (web, academic, archive), each with a rigid input/output contract
- C) Have the coordinator pre-classify every research task and inject the intended backend name into the subagent's prompt
- D) Add a `backend` enum parameter to `fetch_data` and keep the free-form request string for everything else
**Answer:** B
**Explanation:** When description enrichment has been tried and a generic do-everything tool still misfires, the remediation ladder says to split it into purpose-specific tools with defined contracts. A doubles down on the failed strategy of describing away an inherently ambiguous interface. C moves the routing problem into prompt plumbing instead of fixing the tool boundary. D narrows one dimension but keeps the free-form contract that produces malformed requests, so it treats the symptom rather than the structure.

### Q d2-02-q01
topic: d2-02
scenario: Customer Support Resolution Agent
**Stem:** A customer asks for a refund on an order that is 45 days old, past the 30-day return window. `process_refund` returns the string "operation failed", and the agent retries the call five times with slightly different arguments before giving up. How should the tool report this failure?
- A) Return a JSON-RPC protocol error so the agent's SDK surfaces the failure at the transport layer before the model wastes turns on it
- B) Return the same error but add exponential backoff guidance so the retries at least spread out
- C) Return a tool result with `isError`, a business-error category, `retriable: false`, and a policy explanation
- D) Return a successful result containing an empty refund object so the agent moves on without looping
**Answer:** C
**Explanation:** A business-rule violation can never succeed on retry, so the tool must say so structurally — retriable false plus an explanation lets the agent stop retrying and explain the policy to the customer. A is the wrong layer: the tool executed successfully and hit a business rule, which is a tool result, not a protocol error. B optimizes retries that should never happen at all. D disguises a real policy denial as success, hiding the failure and producing a wrong answer to the customer.

### Q d2-02-q02
topic: d2-02
scenario: Multi-Agent Research System
**Stem:** In your research system, two failures occur in the same run: the analysis subagent calls `extract_citations` without the required `document_id` parameter, and the search subagent's `web_search` call reaches its upstream API but gets a 503. How should each be reported under MCP?
- A) The missing parameter is a JSON-RPC protocol error because the tool never ran; the 503 is a tool result with `is_error: true` because it happened after successful invocation
- B) Both are JSON-RPC protocol errors, since in both cases the tool failed to produce usable output
- C) Both are `is_error` tool results, so the model can see and react to every failure uniformly
- D) The missing parameter is an `is_error` tool result the model can fix; the 503 is a protocol error because the failure came from infrastructure
**Answer:** A
**Explanation:** The boundary is whether the tool actually executed: a malformed request never runs and is a protocol-level JSON-RPC error, while a post-invocation external failure like a 503 comes back as a tool result flagged is_error so the model can react. B wrongly pushes an executed-then-failed call down to the protocol layer. C hides a malformed request from the protocol layer where it belongs. D has the two cases exactly inverted.

### Q d2-02-q03
topic: d2-02
scenario: Customer Support Resolution Agent
**Stem:** The support agent runs `lookup_order` with a valid customer ID and a correct date range, and the query executes cleanly but matches zero orders. The current implementation returns `isError: true` with "no orders found", and you observe the agent retrying the search with widened date ranges for several turns. What should the tool return instead?
- A) `isError: true` with `retriable: false` so the agent stops widening the search
- B) A validation-category error telling the agent to correct its date-range input and retry with adjusted parameters
- C) A permission-category error so the agent escalates the empty result to a human
- D) A successful result containing an empty list, clearly distinguishable from any access failure
**Answer:** D
**Explanation:** A query that runs and finds nothing is a valid empty result, not an error; reporting it as success with an empty list stops the pointless retry loop while keeping real access failures distinguishable. A still mislabels a valid outcome as a failure, just a non-retryable one. B invents an input problem when the parameters were correct. C escalates a perfectly normal outcome, wasting human attention on non-failures.

### Q d2-02-q04
topic: d2-02
scenario: Multi-Agent Research System
**Stem:** Your search subagent's `fetch_page` tool intermittently returns network timeouts. Currently every timeout is escalated to the coordinator, which re-delegates the whole search task, and traces show most timeouts would have succeeded on a second attempt. What is the correct recovery design?
- A) Keep escalating: the coordinator owns error handling in hub-and-spoke, so all failures must route through it
- B) Have the subagent recognize the transient error category and retry locally, escalating only failures it cannot recover from
- C) Mark timeouts `retriable: false` so the subagent reports partial results immediately instead of stalling
- D) Move `fetch_page` into the coordinator's own tool set so timeouts happen where they can be managed centrally
**Answer:** B
**Explanation:** Transient errors like timeouts and 503s are retryable, and subagents should recover from them locally rather than escalating every hiccup to the coordinator. A misapplies hub-and-spoke: routing communication through the coordinator does not mean forwarding recoverable infrastructure noise. C mislabels a retryable failure as permanent and sacrifices data that a retry would have fetched. D restructures the whole tool distribution to dodge an error-handling category the subagent can handle itself.

### Q d2-02-q05
topic: d2-02
scenario: Customer Support Resolution Agent
**Stem:** You are defining the error contract for all four support-agent tools. Beyond flagging failure via `isError`, which combination of metadata gives the agent what it needs to choose between retrying, fixing its input, explaining a policy, or escalating?
- A) An HTTP status code and the raw stack trace, so the agent has full diagnostic detail
- B) A severity level (info/warn/fatal) plus a correlation ID for the operations team
- C) A single boolean distinguishing user-caused from system-caused failures
- D) An error category, an `isRetryable` boolean, and a human-readable description
**Answer:** D
**Explanation:** Category plus isRetryable plus a readable description maps directly onto the four decision paths — transient errors retry, validation errors mean fix the input, business errors get explained, permission errors escalate. A dumps low-level diagnostics that don't tell the agent which recovery action applies. B is operations telemetry, useful to humans but not a recovery signal for the agent. C collapses four distinct error classes into two, losing the retry-versus-explain-versus-escalate distinction.

### Q d2-03-q01
topic: d2-03
scenario: Multi-Agent Research System
**Stem:** To "keep every subagent unblocked," a teammate configured all four research subagents — search, analyze, synthesize, report — with the system's full set of 18 tools. Tool-selection accuracy has dropped noticeably, and the report-generation agent has begun calling `analyze_document` mid-report instead of formatting the findings it was handed. What is the correct redesign?
- A) Restrict each subagent to the 4–5 tools its role requires, delegating out-of-scope needs to the coordinator
- B) Keep all 18 tools but reorder them so each subagent's role-relevant tools appear first in the list
- C) Add a system-prompt rule to each subagent listing which of the 18 tools it is allowed to use
- D) Keep the shared tool set but raise the coordinator's oversight so it rejects out-of-role tool calls after the fact
**Answer:** A
**Explanation:** Large tool sets measurably degrade selection (18 vs a focused 4–5), and agents holding out-of-role tools drift into misusing them — least privilege for tools plus coordinator delegation is the graded pattern. B leaves the decision-complexity problem intact; ordering is not a selection contract. C enforces a structural rule through prompt wording, which cannot guarantee compliance. D lets the misuse happen and cleans up afterward instead of preventing it.

### Q d2-03-q02
topic: d2-03
scenario: Customer Support Resolution Agent
**Stem:** Your support pipeline post-processes every agent turn by parsing the arguments of a `classify_ticket` tool call into a database; `classify_ticket` is the only tool the agent has. In about 5% of runs under `tool_choice: "auto"`, the model answers in plain text and the pipeline crashes on the missing tool call. How do you guarantee the model never replies in plain text?
- A) Add "you must always call a tool" to the system prompt so the model stops replying in text
- B) Wrap the parser in a retry loop that re-sends the request whenever no tool call is present
- C) Set `tool_choice: "any"` so the model must call some tool from its list on every single request
- D) Keep `"auto"` but lower temperature so the plain-text completions become less likely
**Answer:** C
**Explanation:** "any" is the mode that guarantees the model calls some tool from the list, which is exactly how you get structured output reliably in an automated pipeline. A relies on prompt wording to enforce a rule that must always hold — a structural guarantee belongs in configuration, not instructions. B tolerates the failure and pays for it with retries instead of eliminating it. D reduces the frequency of plain-text replies but cannot guarantee they never occur.

### Q d2-03-q03
topic: d2-03
scenario: Multi-Agent Research System
**Stem:** Your synthesis subagent needs to check small facts constantly — dozens of times per report, and most checks are simple lookups. Today every check is delegated back through the coordinator, which adds latency, but you are wary of handing the synthesis agent the full-powered `web_search` tool after past misuse. What is the right design?
- A) Accept the latency: cross-role needs must always route through the coordinator in hub-and-spoke
- B) Give the synthesis agent a narrow `verify_fact` tool for the simple checks, routing complex ones through the coordinator
- C) Give it the full `web_search` tool but constrain usage with a strict system-prompt instruction limiting it to verification queries
- D) Spawn a dedicated verification subagent that the synthesis agent calls directly for every check
**Answer:** B
**Explanation:** A genuine high-frequency, mostly-simple cross-role need is the flagship case for a narrow scoped tool — verify_fact handles the routine checks while complex verifications still go through the coordinator. A ignores that scoped access exists precisely to relieve this bottleneck. C hands over the generic tool and leans on prompt wording, which cannot enforce the constraint. D breaks hub-and-spoke by adding direct subagent-to-subagent communication and heavy machinery for a need a scoped tool solves.

### Q d2-03-q04
topic: d2-03
scenario: Customer Support Resolution Agent
**Stem:** Compliance requires that the support agent verify identity by calling `get_customer` before any other tool runs in a session. The current build states this ordering in the system prompt, but audits show roughly 2% of sessions start with `lookup_order` instead. How do you make the ordering guaranteed?
- A) Move the ordering rule to the top of the system prompt and repeat it in each tool description
- B) Set `tool_choice: "any"` on the first turn so the model is forced to pick a tool rather than reply in text
- C) Have `lookup_order` return an error whenever it is called before `get_customer` in the same session
- D) Force `get_customer` by name via tool_choice on the first request, then switch to `"auto"`
**Answer:** D
**Explanation:** Forced tool selection is the mechanism for guaranteeing a specific prerequisite step runs first; switching back to auto afterward restores normal behavior. A strengthens prompt wording, which by definition cannot guarantee sequencing. B guarantees a tool call but not which tool, so lookup_order can still run first. C only guards lookup_order — every other tool can still run before get_customer, so it fails the actual compliance rule, and even on the one path it covers it burns a failed turn per violation instead of preventing it.

### Q d2-03-q05
topic: d2-03
scenario: Multi-Agent Research System
**Stem:** After you added `web_search` to the synthesis subagent "so it could double-check sources," its reports started arriving late and half-synthesized: traces show it spending most of its turns running new searches instead of synthesizing the material it was handed. What does this failure mode illustrate, and what is the fix?
- A) Attention drift from an out-of-role tool; remove it and delegate search needs to the coordinator
- B) The web_search description lacked a boundary statement; enrich it to say synthesis agents should use it sparingly
- C) The model needs an explicit turn budget; cap synthesis at a fixed number of tool calls per report
- D) The synthesis prompt is under-specified; add instructions ranking synthesis above verification in priority
**Answer:** A
**Explanation:** This is the canonical attention-drift failure — a synthesis agent handed a search tool starts searching instead of synthesizing — and the remedy is least privilege: withdraw the out-of-role tool and route search through the coordinator. B treats a role-scoping problem as a description problem; no boundary sentence makes the tool belong in this agent's kit. C caps the symptom while leaving the misused tool in place. D leans on prompt priority language to counter a structural mis-distribution, which prompts cannot reliably do.

### Q d2-04-q01
topic: d2-04
scenario: Developer Productivity with Claude
**Stem:** A developer on your team set up the staging-database MCP server and it works perfectly in her Claude Code sessions, but when three teammates clone the repository the server does not appear for any of them. What went wrong and where should the configuration live?
- A) The teammates have not restarted Claude Code since cloning; tools are only discovered at connection time
- B) The server binary was not committed alongside the config; MCP servers must be vendored into the repo
- C) The server was configured at user scope in `~/.claude.json` rather than a project-scoped `.mcp.json` committed to the repo
- D) The teammates lack the server's credentials, so Claude Code silently hides the server from their tool list until valid credentials appear
**Answer:** C
**Explanation:** A server that works for one developer and nobody else is the classic user-scope symptom — ~/.claude.json never reaches version control, while project-scoped .mcp.json ships with the repo to every teammate. A misuses a true fact (connection-time discovery) as a diagnosis; no restart reveals config that was never shared. B is wrong because .mcp.json references how to run a server, not a vendored binary. D invents silent credential-based hiding; missing credentials produce errors, not an absent configuration.

### Q d2-04-q02
topic: d2-04
scenario: Developer Productivity with Claude
**Stem:** You are moving the team's GitHub MCP server into the project's `.mcp.json` so everyone gets it on clone, but the server needs a personal access token, and committing a token to the repository is out of the question. How should the committed configuration handle the credential?
- A) Commit `.mcp.json` with the token field blank and have each developer fill it in locally, git-ignoring their changes
- B) Reference the token as `${GITHUB_TOKEN}` in `.mcp.json` and let each developer set it in their local environment
- C) Keep the GitHub server at user scope, since any server requiring credentials cannot be project-scoped
- D) Encrypt the token in `.mcp.json` and distribute the decryption key through the team password manager
**Answer:** B
**Explanation:** .mcp.json supports environment variable expansion precisely for this case — the committed file stays safe while each developer's real token lives in their local environment. A creates a permanently-dirty tracked file and a footgun where someone eventually commits their token. C is a false constraint; credentialed servers are exactly what variable expansion enables at project scope. D adds key-distribution machinery for a problem the config format already solves natively.

### Q d2-04-q03
topic: d2-04
scenario: Customer Support Resolution Agent
**Stem:** Your support agent's order-database MCP server runs as a process on the same machine as the agent. A teammate proposes configuring it with SSE transport "so we're ready if we ever move it to its own host later." Which transport should you configure today, and why?
- A) SSE, because standardizing on one network transport across all servers simplifies operations
- B) SSE, because database-backed servers need persistent connection streaming — a capability stdio's pipe model cannot provide
- C) Either transport behaves identically for a local process, so the choice is purely a matter of team style
- D) stdio, because a same-machine server needs no network hop or authentication design
**Answer:** D
**Explanation:** stdio is the default for a server that can live on the same machine: it runs over stdin/stdout with no network latency and no auth to design, while SSE earns its complexity only for remote hosts. A pays a real, ongoing cost for hypothetical future portability. B invents a streaming requirement; stdio serves database-backed servers fine locally. C is false — SSE adds latency and an authentication surface that stdio avoids entirely.

### Q d2-04-q04
topic: d2-04
scenario: Developer Productivity with Claude
**Stem:** Your team wants Claude Code to work with your issue tracker, a mainstream product used by thousands of companies. An engineer has sketched a two-week plan to write a custom MCP server for it, arguing the team will want control over the implementation. What should you recommend?
- A) Adopt an existing community MCP server for the tracker, reserving custom server development for genuinely team-specific workflows
- B) Build the custom server: owning the integration code is worth two weeks for a tool the team uses daily
- C) Skip MCP and have the agent drive the tracker's REST API directly through Bash and curl
- D) Build a thin custom wrapper around the community server so the team controls the interface without owning the whole implementation
**Answer:** A
**Explanation:** For standard integrations the graded answer is buy before build — prefer existing community MCP servers and write custom ones only for workflows unique to your team. B spends two weeks re-implementing a solved problem and takes on permanent maintenance. C abandons the standard that exists precisely so integrations plug into any compliant client. D adds a wrapper layer with no identified team-specific need to justify it.

### Q d2-04-q05
topic: d2-04
scenario: Customer Support Resolution Agent
**Stem:** Traces show your support agent starting each session by firing exploratory tool calls — listing tables, sampling rows, probing endpoints — just to learn what the order database contains before it can address the customer's question. Which MCP capability best eliminates this warm-up cost?
- A) A longer system prompt embedding a hand-written summary of the database layout
- B) Increasing the server's tool count so each table gets a dedicated query tool the agent can recognize
- C) MCP resources that expose the database schema as a readable content catalog
- D) Caching the exploratory calls from the agent's first session and replaying the results into every subsequent session
**Answer:** C
**Explanation:** MCP resources exist for exactly this: exposing catalogs like schemas, directory trees, or issue lists so the agent starts with a structured map rather than burning turns exploring. A hand-maintains in a prompt what the server can publish authoritatively and keep current. B inflates the tool count, which degrades selection reliability without conveying structure. D bolts caching machinery onto the exploratory anti-pattern instead of replacing it.

### Q d2-05-q01
topic: d2-05
scenario: Developer Productivity with Claude
**Stem:** Working in an unfamiliar legacy codebase, your agent must find every call site of `calculateTax()`, including calls buried inside wrapper modules that re-export it under the same name. Which built-in tool does this job?
- A) Glob, matching `**/*tax*` to collect the files most likely to contain the calls
- B) Read, loading the module that defines `calculateTax()` to see what references it
- C) Bash, walking the directory tree and collecting candidate files for inspection
- D) Grep, searching file contents across the codebase for the function name
**Answer:** D
**Explanation:** Finding call sites is a content search — Grep scans file contents for a pattern, which is exactly how you trace a function's usage across wrapper modules. A matches file names, and call sites live in files whose names say nothing about tax. B shows the definition, not the callers scattered across the codebase. C reinvents file discovery without searching contents, leaving the actual call sites unfound.

### Q d2-05-q02
topic: d2-05
scenario: Developer Productivity with Claude
**Stem:** A developer new to Claude Code asks why the Edit tool requires a unique snippet of existing text to anchor a change, rather than accepting a line number like every diff tool they have used. What is the reason for this design?
- A) Models miscount lines across large files, so a line-number edit can land a few lines off and corrupt code
- B) Line numbers change whenever any earlier edit is applied, so anchoring by text avoids recomputing offsets between edits
- C) Unique-string matching lets Edit apply the same change to every occurrence in one call, which line numbers cannot express
- D) The tool never reads the file before editing, so text anchors are the only addressing scheme available to it
**Answer:** A
**Explanation:** The design guards against the model's weakness: language models miscount lines over large contexts, so a "line 412" edit can silently land in the wrong place, whereas a unique text anchor cannot drift. B describes a real property of line numbers but is not the model-reliability rationale behind this tool's design. C is backwards — Edit's unique-match requirement means it targets one occurrence, not all of them. D is false; the constraint comes from model reliability, not from the tool being unable to read files.

### Q d2-05-q03
topic: d2-05
scenario: Developer Productivity with Claude
**Stem:** Your agent tries to Edit a legacy validation module, anchoring on `return true`, and the call fails because that exact string appears dozens of times in the file. Attempts to grow the anchor keep colliding with the file's heavily copy-pasted structure. What is the correct fallback?
- A) Switch to a line-number-based edit, since text anchoring has been exhausted in this file
- B) Read the full file, then Write the complete modified version back
- C) Use Bash with sed to modify the target line in place, bypassing the uniqueness check
- D) Split the file into smaller modules first so each fragment contains the anchor only once
**Answer:** B
**Explanation:** When no unique anchor exists, the documented fallback is Read the whole file and Write the complete modified contents. A reaches for line-number addressing, which Edit deliberately avoids because models miscount lines. C bypasses the safety property rather than working within the toolset, and a sed pattern hits the same non-uniqueness problem. D restructures production code purely to satisfy an editing tool — massive collateral change for a one-line fix.

### Q d2-05-q04
topic: d2-05
scenario: Developer Productivity with Claude
**Stem:** Before planning a Python 3 migration, your agent needs the full inventory of `.py` files across a large monorepo. Context budget is tight, so the inventory step must not pull any file contents into the window. Which tool fits?
- A) Grep for `import` statements, since every Python file contains at least one
- B) Read the repository root directory listing and recurse manually into each package
- C) Glob with a `**/*.py` pattern, which matches file paths without reading any contents
- D) Bash running `cat` over candidate files to confirm each one is really Python
**Answer:** C
**Explanation:** Matching files by extension is a name/path job — Glob does it without touching file contents, making it fast and token-cheap, exactly what the constraint demands. A searches contents for a pattern many Python files could lack and spends tokens the task forbids. B turns one pattern match into a slow manual crawl of directory listings. D reads file contents wholesale, the very cost the question rules out.

### Q d2-05-q05
topic: d2-05
scenario: Developer Productivity with Claude
**Stem:** Your agent must diagnose a payment bug somewhere in a sprawling legacy service nobody on the team understands. Its first move is to Read every file in the payments module "to build complete context," and it exhausts the context window before forming a hypothesis. What exploration strategy should it use instead?
- A) Read only the module's largest files first, since core logic usually concentrates there
- B) Glob the module for all source files and read them in dependency order
- C) Ask Bash to dump the module's directory tree, then read files alphabetically until the bug appears
- D) Grep for the error message and entry points, then Read files selectively, following imports
**Answer:** D
**Explanation:** The graded pattern is incremental understanding: Grep to locate entry points and relevant symbols, then selective Reads that trace imports and execution flow — comprehension grows without flooding the window. A still bulk-reads on a size heuristic that has no connection to where the bug lives. B fixes the ordering but keeps the read-everything cost that exhausted the context. C is bulk reading with an arbitrary ordering, the same anti-pattern wearing a different sort key.

---
id: d2-04
domain: 2
domain-name: Tool Design & MCP Integration
weight: 18
title: MCP Server Integration & Configuration
task-statement: "2.4 Integrate MCP servers into Claude Code and agent workflows"
scenarios: [1, 4]
---

## Lesson

MCP is the open standard that lets one server — a database connector, a wiki, a payment system — plug into any compliant client without model-specific glue code. Integrating a server into Claude Code is mostly a scoping and configuration exercise, and the exam tests whether you put the configuration in the right place.

There are two scopes to know. Project scope lives in a `.mcp.json` file inside the repository: it is committed to version control, so every teammate who clones the repo gets the same server — the right home for shared team tooling like a staging-database connector. User scope lives in `~/.claude.json` in your home directory: personal and experimental servers that should not be imposed on the team. The classic diagnostic mirrors the CLAUDE.md hierarchy question — if a server works for one developer but nobody else, it was configured at user scope instead of project scope.

Committing configuration raises the credentials question, and `.mcp.json` answers it with environment variable expansion: reference secrets as variables (e.g., `${GITHUB_TOKEN}`) so the committed file stays safe while each developer's real token stays in their local environment. Secrets never enter version control.

Two more mechanics round out the topic. Tools from every configured MCP server are discovered at connection time — the client learns what a server offers when it connects, which is also why enhancing MCP tool descriptions to explain capabilities and outputs in detail pays off for selection reliability. And MCP resources expose content catalogs — an issue-tracker summary list, a directory tree, a database schema — giving the agent a structured map up front instead of forcing blind exploratory tool calls.

On transport: stdio runs the server locally over stdin/stdout with no network latency or auth to design, and is the default whenever the server can live on the same machine; SSE is only justified when the server must run on a different host. Finally, prefer existing community MCP servers for standard integrations — build custom only for genuinely team-specific workflows.

## Key facts

- Project-scoped MCP servers go in `.mcp.json` in the repository — shared with the team via version control; right for shared tooling.
- User-scoped MCP servers go in `~/.claude.json` — personal or experimental servers not forced on teammates.
- `.mcp.json` supports environment variable expansion (e.g., `${GITHUB_TOKEN}`) so credentials stay local; secrets are never committed.
- Tools from all configured MCP servers are discovered at connection time.
- Detailed MCP tool descriptions (capabilities and outputs) should be enhanced just like native tool descriptions — they drive selection.
- MCP resources expose content catalogs (issue lists, directory trees, schemas), reducing blind exploratory tool calls.
- Prefer existing community MCP servers over custom implementations for standard integrations; build custom only for team-specific needs.
- stdio transport is the default for a server on the same machine (no network, no auth overhead); SSE is for servers that must run on a remote host.

## Exam traps

- Putting a team-shared server in `~/.claude.json` — it never reaches version control, so teammates lack it; shared tooling belongs in project-scoped `.mcp.json`.
- Hardcoding an API key or password into a committed `.mcp.json` — the graded answer uses environment variable expansion.
- Choosing SSE transport for a server running on the same machine as the client — stdio is correct; SSE adds latency and authentication design for no benefit.
- Writing a custom MCP server for a standard integration (e.g., a mainstream issue tracker) when a community server exists — buy before build.

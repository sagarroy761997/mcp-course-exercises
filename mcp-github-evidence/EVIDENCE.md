# GitHub MCP server in two tools, one shared config

Shared config: `mcp.json` (identical `mcpServers.github` entry used by both tools). It points at `github-mcp.sh`, which exports a token from `gh auth token` at run time and runs `npx -y @modelcontextprotocol/server-github`. No token is stored in any file.

| | Tool A: Claude Code | Tool B: MCP Inspector CLI |
|---|---|---|
| Registered with | `claude mcp add-json github '<same entry>'` | `--config mcp.json --server github` |
| Server connects | Yes. `claude mcp list` shows "Connected" (toolA-claude-code-health.log) | Yes (toolB-inspector.log) |
| `list_issues` on sagarroy761997/DSA | Returned 0 issues via `claude -p` with only `mcp__github__list_issues` allowed (toolA-claude-code.log) | Returned `[]`, matching `gh issue list` (toolB-inspector.log) |
| `search_repositories` | Not run | Returned real repositories (toolB-inspector-search.log) |

Note: the first Tool A attempts failed with "OAuth session expired"; after re-login the call succeeded. DSA has no issues, so both tools show an empty result that matches `gh issue list`.
Docker was not running, so the npx server was used instead of the Docker image.

## Round 2: non-empty result (repo sagarroy761997/mcp-course-exercises)
Three test issues were created with `gh`, then listed through the MCP server in both tools:

| Tool | Result | Log |
|---|---|---|
| Claude Code (`claude -p`, `list_issues` only) | 3 issues: #1, #2, #3 | toolA-claude-code-issues.log |
| MCP Inspector CLI (same `mcp.json`) | 3 issues: #3, #2, #1 | toolB-inspector-issues.log |

Note: Claude Code's `local` MCP registration is tied to the folder where `claude mcp add-json` ran, so the check must run from the original `mcp-github-evidence` folder.

Screenshot of Tool B (Inspector web UI, same mcp.json) running `list_issues` successfully: `toolB-inspector-ui-list_issues.jpg`. It shows issues #3, #2 and #1 with their titles and state, and the message log shows `TOOLS/CALL list_issues` OK. To fit all three on screen, the other fields of each issue were collapsed using the editor's fold feature (the gaps in the line numbers); the data itself is unchanged.

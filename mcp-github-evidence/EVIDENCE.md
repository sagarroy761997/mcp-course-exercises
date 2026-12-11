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

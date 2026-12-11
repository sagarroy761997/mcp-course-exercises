# AGENTS.md

Guidance for AI coding agents working in this repo.

## What this repo is
Hands-on exercises from Anthropic's "Introduction to Model Context Protocol" course:

| Path | Purpose |
|---|---|
| `mcp-doc-server/` | Python MCP server from the course: 2 tools (`read_doc_contents`, `edit_document`), 2 resources (`docs://documents`, `docs://documents/{doc_id}`), 1 prompt (`format`), plus `test_client.py`. |
| `mcp-github-evidence/` | One shared GitHub MCP config (`mcp.json` + `github-mcp.sh` launcher) used in two clients, with logs and a screenshot of `list_issues` succeeding in each. |
| `MCP-course-study-guide.md` | Condensed study guide with a self-test. |

## Commands
Run from `mcp-doc-server/` (requires `uv`):
```bash
uv run test_client.py          # exercises every tool, resource and prompt over stdio
uv run mcp dev mcp_server.py   # MCP Inspector web UI (default http://127.0.0.1:6274)
```
Run from `mcp-github-evidence/` (requires `gh` logged in, plus Node/`npx`):
```bash
npx -y @modelcontextprotocol/inspector --cli --config mcp.json --server github \
  --method tools/call --tool-name list_issues \
  --tool-arg owner=sagarroy761997 --tool-arg repo=mcp-course-exercises --tool-arg state=all
```

## Conventions and constraints
- **Pin `mcp<2`.** The course code uses `from mcp.server.fastmcp import FastMCP`. mcp 2.x renamed it to `MCPServer` and removes that import. Do not bump the pin without migrating `mcp_server.py` and `test_client.py`.
- **Never store tokens.** `github-mcp.sh` reads the GitHub token from `gh auth token` at run time. Do not put tokens in `mcp.json`, scripts, logs or commits. Scan for `gho_`, `ghp_`, `github_pat_` before committing.
- **`mcp.json` has an absolute local path** to `github-mcp.sh`. Change it to your own checkout path (see open issue about replacing it with a placeholder).
- **Claude Code `local` MCP registration is per folder.** Register the server with `claude mcp add-json github '<entry from mcp.json>'` and run `claude -p` from that same folder, or it will report no GitHub server.
- Documents in `mcp_server.py` live in an in-memory dict, so edits reset on restart. Tests may mutate them (`test_client.py` edits `plan.md`).
- Keep tool, resource and prompt descriptions accurate: Claude reads them to decide what to call.
- The repo is **public**. Logs may show the owner's GitHub username and repo names; do not add private data.

## Verifying changes
- Server changes: `uv run test_client.py` must list all 5 items and print `isError = True` for the missing-document case.
- Config changes: `claude mcp list` should show `github ... Connected`, and the Inspector CLI command above should return JSON.
- Evidence changes: update `mcp-github-evidence/EVIDENCE.md` and keep logs honest, including failed attempts.

## Git workflow
- Branch: `main`. Commit messages are short and imperative.
- Do not push without being asked; this is a public repo.

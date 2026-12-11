# DocumentMCP: server from the "Introduction to MCP" course

| Primitive | Name | Notes |
|---|---|---|
| Tool | `read_doc_contents(doc_id)` | model-controlled |
| Tool | `edit_document(doc_id, old_str, new_str)` | find and replace |
| Resource | `docs://documents` | JSON list of document ids |
| Resource | `docs://documents/{doc_id}` | text/plain contents (templated) |
| Prompt | `format(doc_id)` | user-controlled, rewrites a doc as Markdown |

Documents live in an in-memory dict, so edits reset on restart.

```bash
uv run test_client.py              # automated check of every primitive
uv run mcp dev mcp_server.py       # MCP Inspector at http://127.0.0.1:6274
claude mcp add documents -- uv --directory "$(pwd)" run mcp_server.py   # use it from Claude Code
```

`mcp` is pinned to `<2` because the course code uses `FastMCP` from the 1.x SDK (2.x renamed it to `MCPServer`).

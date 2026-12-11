# MCP course exercises

Hands-on work from Anthropic's "Introduction to Model Context Protocol" course.

- `mcp-doc-server/` is the course's document MCP server (2 tools, 2 resources, 1 prompt) plus a test client.
- `mcp-github-evidence/` is one GitHub MCP config reused in Claude Code and the MCP Inspector CLI, with logs of a real action in each. `mcp.json` holds an absolute path to the launcher; change it to your own checkout path.
- `MCP-course-study-guide.md` is a condensed study guide with a self-test.

No tokens are stored: the GitHub launcher reads one from `gh auth token` at run time.

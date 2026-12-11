# Introduction to Model Context Protocol: Study Guide

Built from the lesson text of the Anthropic Academy course (Skilljar). The "Welcome" lesson, the survey and the final assessment were not read or taken.

## 1. What MCP is
- A communication layer that gives Claude tools and context without you writing the integration code.
- An **MCP server** wraps an outside service (GitHub, AWS...) and exposes tools, prompts and resources in a standard way.
- Your app runs an **MCP client** that connects to those servers.
- MCP is not the same as tool use. Tool use is how Claude calls tools. MCP decides who wrote the tools and where they live.
- Anyone can write a server. Service providers often publish official ones.

## 2. Clients and message flow
- The client is the bridge between your app and the MCP servers.
- It is **transport agnostic**. The common setup is stdio on the same machine, but HTTP, WebSockets and others also work.
- Main messages: `ListToolsRequest` / `ListToolsResult` and `CallToolRequest` / `CallToolResult`.
- Flow for "What repos do I have?":
  1. The user asks your app.
  2. The app asks the client for the tool list (`ListTools`).
  3. The app sends the query plus the tools to Claude.
  4. Claude decides to call a tool.
  5. The app asks the client to run it (`CallTool`).
  6. The MCP server calls the GitHub API and returns a `CallToolResult`.
  7. The app sends the result to Claude.
  8. Claude writes the final answer, and the app shows it to the user.

## 3. Building a server (Python SDK)
```python
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("DocumentMCP", log_level="ERROR")

@mcp.tool(name="read_doc_contents", description="Read the contents of a document and return it as a string.")
def read_document(doc_id: str = Field(description="Id of the document to read")):
    ...
```
- Decorators plus type hints and Pydantic `Field` descriptions generate the JSON schema for you.
- Raise normal Python exceptions for errors.

## 4. Testing with the Inspector
```bash
mcp dev mcp_server.py        # or: uv run mcp dev mcp_server.py
```
- Open the local URL (usually http://127.0.0.1:6274) and click **Connect**.
- The tabs are Tools, Resources (and Resource Templates) and Prompts.
- State persists between calls, so you can run an edit and then a read to check it.

## 5. Client code
```python
async def list_tools(self):  return (await self.session().list_tools()).tools
async def call_tool(self, name, input): return await self.session().call_tool(name, input)
```
- The client has two parts: your wrapper class (it handles cleanup) and the SDK's `ClientSession`.
- In real projects you usually build either the client or the server, not both.

## 6. Resources (app-controlled, like GET)
- **Direct** resources have a static URI: `@mcp.resource("docs://documents", mime_type="application/json")`.
- **Templated** resources take parameters in the URI: `"docs://documents/{doc_id}"`.
- The client sends `ReadResourceRequest(uri)` and gets back a `ReadResourceResult`. Check `mimeType` and parse JSON when it is `application/json`.
- Use case: `@mention` autocomplete and injecting document content into the prompt, so Claude doesn't need a tool call.

## 7. Prompts (user-controlled)
- Pre-written, tested instruction templates: `@mcp.prompt(name="format", ...)`, returning `list[base.Message]`.
- The client calls `list_prompts()` and `get_prompt(name, args)`.
- In the CLI app, `/format doc_id` is a prompt.

## 8. The three primitives

| Primitive | Controlled by | Use it to | Example |
|---|---|---|---|
| Tools | Model (Claude) | Give Claude new capabilities | Run JavaScript |
| Resources | App | Feed data to the UI or add context | "Add from Google Drive" |
| Prompts | User | Trigger predefined workflows | Slash commands, workflow buttons |

Memory hook: tools serve the model, resources serve your app, prompts serve your users.

## Self-test
1. Why is MCP not a replacement for tool use?
2. Name the two request/result pairs you use most between client and server.
3. Direct vs. templated resource: what is the difference?
4. Who decides when a tool runs? A resource? A prompt?
5. What command starts the Inspector?
6. Why return a `mimeType` from a resource?

Answers: (1) Tool use is how Claude calls tools. MCP only provides ready-made tools. (2) ListTools and CallTool. (3) A static URI versus a URI with parameters. (4) Model, app, user. (5) `mcp dev server.py`. (6) So clients know how to parse the data.

## Resources to go deeper
- Spec and docs: https://modelcontextprotocol.io
- Python SDK: https://github.com/modelcontextprotocol/python-sdk
- Reference servers: https://github.com/modelcontextprotocol/servers
- Inspector: `npx @modelcontextprotocol/inspector`
- Course: https://anthropic.skilljar.com/introduction-to-model-context-protocol (the Anthropic Academy page says this legacy site closes in early December 2026)

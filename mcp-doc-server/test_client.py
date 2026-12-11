"""Minimal MCP client: connects over stdio and exercises every primitive."""
import asyncio, json
from mcp import ClientSession, StdioServerParameters, types
from mcp.client.stdio import stdio_client
from pydantic import AnyUrl


async def main():
    params = StdioServerParameters(command="uv", args=["run", "mcp_server.py"])
    async with stdio_client(params) as (r, w):
        async with ClientSession(r, w) as s:
            await s.initialize()
            print("TOOLS:", [t.name for t in (await s.list_tools()).tools])
            print("RESOURCES:", [str(x.uri) for x in (await s.list_resources()).resources])
            print("TEMPLATES:", [x.uriTemplate for x in (await s.list_resource_templates()).resourceTemplates])
            print("PROMPTS:", [p.name for p in (await s.list_prompts()).prompts])

            res = await s.call_tool("read_doc_contents", {"doc_id": "plan.md"})
            print("READ plan.md:", res.content[0].text)
            await s.call_tool("edit_document", {"doc_id": "plan.md", "old_str": "project's", "new_str": "MCP project's"})
            res = await s.call_tool("read_doc_contents", {"doc_id": "plan.md"})
            print("AFTER EDIT:", res.content[0].text)
            res = await s.call_tool("read_doc_contents", {"doc_id": "nope.md"})
            print("ERROR CASE isError =", res.isError)

            lst = (await s.read_resource(AnyUrl("docs://documents"))).contents[0]
            print("RESOURCE list:", json.loads(lst.text))
            one = (await s.read_resource(AnyUrl("docs://documents/spec.txt"))).contents[0]
            print("RESOURCE spec.txt:", one.mimeType, "|", one.text)

            msgs = (await s.get_prompt("format", {"doc_id": "plan.md"})).messages
            print("PROMPT format ->", msgs[0].role, "|", "plan.md" in msgs[0].content.text)


asyncio.run(main())

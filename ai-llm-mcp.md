* https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro
* https://modelcontextprotocol.io/docs/2026-07-28/sdk
* https://github.com/modelcontextprotocol
* https://github.com/modelcontextprotocol/python-sdk
* https://github.com/dgellow/mcp-front

#### MCP
* “USB-C for AI.” 
* is an open protocol that standardizes how AI applications connect to external data sources and tools. It was introduced by Anthropic in November 2024.
* the standard for providing context to LLMs and AI agents, allowing them to function at a high level in real world, operational scenarios
*  MCP defines a complete protocol for three types of capabilities that a server can expose to an AI application: 
  * tools (actions the AI can take), 
  * resources (data the AI can read), and 
  * prompts (templates that guide the AI’s behavior). 

#### DBT MCP
* https://github.com/dbt-labs/dbt-mcp/tree/main

#### FastMCP
    Something that makes it easy to define tools (decorators for Python functions)
    A runtime to start the MCP Server
    A basic MCP Client to interface with the server

* Define a tool
Python

  
```
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Demo")

@mcp.tool()
def get_weather(location: str) -> str:
    """Fetch the weather forecast for a given location."""
    ...
```

  
* Framework PydanticAI

* Start a local MCP server:‍
Shell
```
mcp dev ... path.to.your.module
```
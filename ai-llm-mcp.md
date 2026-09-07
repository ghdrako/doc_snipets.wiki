* https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro
* https://modelcontextprotocol.io/docs/2026-07-28/sdk
* https://github.com/modelcontextprotocol
* https://github.com/modelcontextprotocol/python-sdk
* https://github.com/dgellow/mcp-front
*
#### MCP
* “USB-C for AI.” 
* is an open protocol that standardizes how AI applications connect to external data sources and tools. It was introduced by Anthropic in November 2024.
* the standard for providing context to LLMs and AI agents, allowing them to function at a high level in real world, operational scenarios
*  MCP defines a complete protocol for three types of capabilities that a server can expose to an AI application: 
  * tools (actions the AI can take), 
  * resources (data the AI can read), and 
  * prompts (templates that guide the AI’s behavior). 

MCP as defining a contract between two parties: the AI application that wants to use external capabilities and the server that provides those 
capabilities. The protocol covers three main areas:
*  **Tools** as a function that the AI model can call when it needs to do something in the real world. Checking the weather, querying a database, sending an email, creating a calendar event. Each tool has a name, a description (so the AI knows when to use it; it’s still powered by a large language model), and a schema that defines its input parameters and output format. AI application discovers these tools automatically. You do not need to hardcode anything on the client side. The server announces what it can do, and the client figures out the rest.
*  **Resources** - represent data that the AI can read for context. While tools are about taking actions, resources are about providing information. A resource might be a file, a database record, a configuration setting, or any other piece of data that helps the AI understand the current context. Resources can be static (a fixed piece of data) or dynamic (generated on demand based on a template). They have URIs for identification and can include metadata that helps the AI understand what it is looking at.
* **Prompts** - are reusable templates that guide the AI’s behavior. They allow the server to provide structured instructions that the AI can follow. Think of them as recipes: a prompt might define a specific workflow, like “analyze this code and suggest improvements” or “translate this document while preserving technical terminology.”Prompts can include parameters, making them dynamic and adaptable to different situations. They are a powerful way to encapsulate domain expertise and make it available to AI applications without requiring the client to know the details. You get to define the what and the how, and the AI takes care of the rest

### Architecture
MCP organizes every interaction into three distinct layers: the host, the client, and the server. Application (the host) does not talk directly to the external service. Instead, it uses a client layer that knows how to open connections, send requests, and translate responses back into something your code understands. MCP follows the same separation of concerns, and each layer has a clear, well-defined job.
<img width="687" height="477" alt="obraz" src="https://github.com/user-attachments/assets/30e79086-b1af-4a60-90b4-193871fa0b81" />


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
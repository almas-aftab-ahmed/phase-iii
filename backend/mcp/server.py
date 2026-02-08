from typing import Callable, Dict, Any

class MCPServer:
    def __init__(self):
        self.tools: Dict[str, Callable] = {}

    def register_tool(self, name: str, func: Callable):
        self.tools[name] = func

    async def execute_tool(self, name: str, **kwargs) -> Any:
        if name not in self.tools:
            raise ValueError(f"Tool '{name}' not registered.")
        
        # MCP tools must be stateless, so we just call the function
        result = await self.tools[name](**kwargs)
        return result

# Initialize the MCP Server
mcp_server = MCPServer()

# Assignment 3: Project Showcase

Project link: https://github.com/nikhiljangid120/team-mcp-gateway

Why it was hard (3 lines):
1. Routing 31 tools from 3 different upstream MCP servers through one gateway meant normalizing tool schemas and isolating namespaces so tool names never clashed.
2. Writing the custom NestJS WooCommerce adapter required strict RBAC (Admin/Member) and API key checks so an LLM assistant could not trigger unauthorized store actions.
3. Deploying the services on K3s (Azure VM) while logging every tool call and its latency to PostgreSQL meant debugging pod networking, persistent storage, and failure handling end to end.

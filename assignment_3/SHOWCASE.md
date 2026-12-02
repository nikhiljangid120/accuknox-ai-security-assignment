# Assignment 3: Project Showcase

## Project Link
[Unified MCP Gateway: Agentic Tool Orchestration Platform](https://github.com/nikhiljangid120/team-mcp-gateway)

## 3 Lines on Why It Was Hard
1. Routing 31 tools across 3 separate upstream MCP servers through one gateway required namespace isolation and schema normalization so tool calls wouldn't collide or break LLM contracts.
2. Building the custom NestJS WooCommerce adapter meant enforcing strict RBAC (`Admin`/`Member`) and API key auth so an LLM assistant could not trigger unauthorized store actions.
3. Running the microservices on Kubernetes (K3s) on an Azure VM while logging every tool execution and its latency to PostgreSQL required debugging pod networking, persistent state, and failure recovery.

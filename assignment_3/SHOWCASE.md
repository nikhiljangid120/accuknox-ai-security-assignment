# Assignment 3 — Project Showcase

## Project Link
**[Unified MCP Gateway: Agentic Tool Orchestration Platform](https://github.com/nikhiljangid120/team-mcp-gateway)**

## 3 Lines on Why It’s Hard
1. **Collision-free routing & dynamic discovery across 31 tools**: Aggregating 3 heterogeneous upstream Model Context Protocol (MCP) servers behind one unified gateway required deterministic namespace isolation, schema normalization, and request routing without breaking LLM tool-calling contracts.
2. **Enforcing least-privilege security boundaries on agentic actions**: Implementing a custom NestJS WordPress/WooCommerce adapter with role-based access control (`Admin`/`Member`) and scoped API key authentication ensured an LLM cannot escalate privileges or trigger unauthorized store mutations.
3. **Stateful Kubernetes (K3s) orchestration with full execution observability**: Containerizing microservices on K3s on an Azure VM while persisting complete tool execution histories and per-call latencies in PostgreSQL required solving pod networking, secret management, and failure-safe audit logging.

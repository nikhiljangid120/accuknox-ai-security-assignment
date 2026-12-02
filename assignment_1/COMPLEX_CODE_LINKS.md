# Complex Code Links (Assignment 1)

## 1. Most complex Python code I have written

Repo: [faralpha-k8s-flask-mongodb](https://github.com/nikhiljangid120/faralpha-k8s-flask-mongodb)  
Main file: [`app.py`](https://github.com/nikhiljangid120/faralpha-k8s-flask-mongodb/blob/main/app.py) (also [`scripts/load_test.py`](https://github.com/nikhiljangid120/faralpha-k8s-flask-mongodb/blob/main/scripts/load_test.py) and [`scripts/test_endpoints.py`](https://github.com/nikhiljangid120/faralpha-k8s-flask-mongodb/blob/main/scripts/test_endpoints.py))

I built a Flask and MongoDB backend and deployed it on Kubernetes with a StatefulSet, persistent volumes, Secret-based DB credentials, and HPA autoscaling. I don't write Python as my primary backend language (I mostly use TypeScript/NestJS), so setting up the connection handling, health probes, and load-testing scripts to test K8s autoscaling was the most involved Python work I've done.

## 2. Most complex database code I have written

Repo: [team-mcp-gateway](https://github.com/nikhiljangid120/team-mcp-gateway)  
Files:
- [`apps/gateway/src/db/schema.ts`](https://github.com/nikhiljangid120/team-mcp-gateway/blob/main/apps/gateway/src/db/schema.ts)
- [`apps/gateway/src/db/db.service.ts`](https://github.com/nikhiljangid120/team-mcp-gateway/blob/main/apps/gateway/src/db/db.service.ts)
- [`apps/gateway/src/audit/audit.service.ts`](https://github.com/nikhiljangid120/team-mcp-gateway/blob/main/apps/gateway/src/audit/audit.service.ts)

This is the PostgreSQL schema and service layer for my Unified MCP Gateway. It stores team members, RBAC roles (`Admin` and `Member`), scoped API keys, upstream MCP server configs, and full audit logs with execution latencies for every tool call the LLM makes.

I also wrote hybrid vector + keyword queries in [RAG-Chatbot](https://github.com/nikhiljangid120/RAG-Chatbot) using `pgvector` and PostgreSQL BM25.

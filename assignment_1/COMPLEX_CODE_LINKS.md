# Complex Code Links (Assignment 1)

## 1. Most Complex Python Code Written
* Repo: [faralpha-k8s-flask-mongodb](https://github.com/nikhiljangid120/faralpha-k8s-flask-mongodb)
* File: [`app.py`](https://github.com/nikhiljangid120/faralpha-k8s-flask-mongodb/blob/main/app.py) (along with [`scripts/load_test.py`](https://github.com/nikhiljangid120/faralpha-k8s-flask-mongodb/blob/main/scripts/load_test.py) and [`scripts/test_endpoints.py`](https://github.com/nikhiljangid120/faralpha-k8s-flask-mongodb/blob/main/scripts/test_endpoints.py))
* Summary: A Python Flask and MongoDB service deployed on Kubernetes using a StatefulSet, PVC for persistent storage, Secret-based DB auth, and HPA autoscaling. I wrote the backend endpoints, auth/connection handling, and load-testing scripts to verify autoscaling behavior.

## 2. Most Complex Database Code Written
* Repo: [team-mcp-gateway](https://github.com/nikhiljangid120/team-mcp-gateway)
* Files:
  * [`apps/gateway/src/db/schema.ts`](https://github.com/nikhiljangid120/team-mcp-gateway/blob/main/apps/gateway/src/db/schema.ts)
  * [`apps/gateway/src/db/db.service.ts`](https://github.com/nikhiljangid120/team-mcp-gateway/blob/main/apps/gateway/src/db/db.service.ts)
  * [`apps/gateway/src/audit/audit.service.ts`](https://github.com/nikhiljangid120/team-mcp-gateway/blob/main/apps/gateway/src/audit/audit.service.ts)
* Summary: PostgreSQL schema and query layer for an MCP Gateway managing 3 upstream tool servers (31 tools). It handles role-based access (`Admin` / `Member`), scoped API keys, and audit logs that record every tool call and its latency.
* Related project: [RAG-Chatbot](https://github.com/nikhiljangid120/RAG-Chatbot) (combines `pgvector` semantic search with PostgreSQL BM25 keyword search).

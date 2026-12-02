# Complex Code Links — Assignment 1

## 1. Most Complex Python Code Written
* **Repository**: [faralpha-k8s-flask-mongodb](https://github.com/nikhiljangid120/faralpha-k8s-flask-mongodb)
* **Direct File Link**: [`app.py`](https://github.com/nikhiljangid120/faralpha-k8s-flask-mongodb/blob/main/app.py) (with [`scripts/load_test.py`](https://github.com/nikhiljangid120/faralpha-k8s-flask-mongodb/blob/main/scripts/load_test.py) and [`scripts/test_endpoints.py`](https://github.com/nikhiljangid120/faralpha-k8s-flask-mongodb/blob/main/scripts/test_endpoints.py))
* **Why it is non-trivial**:
  * Production-ready Python Flask backend deployed on Kubernetes (`StatefulSet`, `HPA` autoscaling, `PVC` persistent storage, and `Secret`-managed MongoDB authentication).
  * Handles authenticated database connections, health/readiness probes, DNS-based service discovery, and concurrent load testing under autoscaling policies.

---

## 2. Most Complex Database Code Written
* **Repository**: [team-mcp-gateway](https://github.com/nikhiljangid120/team-mcp-gateway)
* **Direct File Links**:
  * [`apps/gateway/src/db/schema.ts`](https://github.com/nikhiljangid120/team-mcp-gateway/blob/main/apps/gateway/src/db/schema.ts)
  * [`apps/gateway/src/db/db.service.ts`](https://github.com/nikhiljangid120/team-mcp-gateway/blob/main/apps/gateway/src/db/db.service.ts)
  * [`apps/gateway/src/audit/audit.service.ts`](https://github.com/nikhiljangid120/team-mcp-gateway/blob/main/apps/gateway/src/audit/audit.service.ts)
* **Why it is non-trivial**:
  * Relational PostgreSQL schema and service layer backing an agentic Model Context Protocol (MCP) Gateway across 3 upstream tool servers (31 tools).
  * Enforces role-based access control (`Admin` / `Member`), scoped API key authentication, and persistent audit logging of every LLM tool execution alongside per-call latencies.
  * *(Additional hybrid vector DB reference)*: [RAG-Chatbot](https://github.com/nikhiljangid120/RAG-Chatbot) combining `pgvector` semantic similarity search with PostgreSQL BM25 keyword search and automated schema initialization.

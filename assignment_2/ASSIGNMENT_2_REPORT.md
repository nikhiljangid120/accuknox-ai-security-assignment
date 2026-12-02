# Assignment 2: AI/LLM Architecture and Vector Databases

Candidate: Nikhil Jangid (nikhiljangid343@gmail.com)

## 1. Self-Rating (A / B / C)

Scale: A = can code independently, B = can code under supervision, C = little or no understanding.

| Area | Rating | Notes |
| :--- | :---: | :--- |
| **LLM** | **A** | Built RAG pipelines (`pgvector` + BM25, SSE streaming, similarity threshold filtering) and an MCP gateway orchestrating 31 tools with RBAC and audit logging. |
| **AI** | **A** | Built agentic tool-calling workflows, an adaptive learning platform (IEEE SEISAE 2026), and an automated AI code complexity tool. |
| **ML** | **B** | Worked with embeddings, cosine similarity, and hybrid ranking; can implement and tune classical ML pipelines with supervision. |
| **Deep Learning** | **B** | Used pre-trained transformer and embedding models in projects; can implement or fine-tune custom models in PyTorch under supervision. |

---

## 2. Key Architectural Components of an LLM-Based Chatbot

A production LLM chatbot needs more than a prompt sent to a model API. In an enterprise or security setting, I break it into these components:

```mermaid
flowchart TB
    User([User UI / SSE Stream]) --> Gateway[1. API Gateway & Auth / RBAC]
    Gateway --> GuardIn[2. Input Guardrails & DLP<br/>Prompt Injection + PII Redaction]
    GuardIn --> Orchestrator[3. Orchestrator / Router<br/>Memory + Intent + Policy]

    Orchestrator --> Retriever[4. Hybrid Retrieval]
    Retriever --> VDB[(Vector DB: Embeddings)]
    Retriever --> KDB[(Keyword Index: BM25)]

    Orchestrator --> MCP[5. MCP Tool Gateway<br/>Scoped API Keys + Validation]

    VDB --> Context[Context Builder & Threshold Filter]
    KDB --> Context
    Context --> LLM[6. LLM Inference & Citations]
    MCP --> LLM

    LLM --> GuardOut[7. Output Check & Secret Scan]
    GuardOut --> User
    Orchestrator --> Audit[(8. Audit & Latency Logs)]
```

### How Each Part Works
1. **Document Ingestion & Chunking**: Parses PDFs/docs, splits them into overlapping chunks, generates embeddings, and attaches metadata (tenant, role, source).
2. **Input Guardrails & DLP**: Scans user prompts for prompt-injection patterns and masks PII or API keys before sending data to external models.
3. **Orchestrator & Memory**: Tracks recent conversation turns and decides whether to answer directly, run retrieval, or call an external tool.
4. **Hybrid Retrieval + Similarity Threshold**: Combines vector search (meaning) with BM25 keyword search (exact terms like error codes or CVE IDs). Dropping chunks below a similarity threshold reduces hallucinations.
5. **Tool Layer (MCP)**: Exposes external APIs or DBs through typed schemas with RBAC and input validation, treating LLM-generated arguments as untrusted input.
6. **Streaming & Output Check**: Streams tokens over Server-Sent Events (SSE) with source citations, and checks outputs for leaked secrets before returning to the user.
7. **Audit & Evals**: Logs token counts, retrieval scores, and tool latencies to debug failures and measure accuracy.

---

## 3. Vector Databases and Selection for a Hypothetical Problem

### What is a Vector Database?
A vector database stores high-dimensional embeddings (lists of floats produced by an embedding model) along with metadata and text payloads, and searches them using Approximate Nearest Neighbor (ANN) algorithms.

Instead of B-tree exact lookups, vector DBs use indexes like **HNSW** (a multi-layer graph that gives fast, high-recall search in memory) or **IVF-PQ** (clustering + quantization to save RAM on very large datasets). Distance is usually measured with cosine similarity, dot product, or L2, combined with metadata filters (for example, filtering by `tenant_id` or `role`).

### Hypothetical Problem
Suppose we need an internal **Security Runbook & CVE Triage Assistant** for a multi-tenant company:
* **Scale**: 500,000+ documents (SOC runbooks, KubeArmor/Kubernetes policies, incident reports, CVE advisories).
* **Requirements**:
  1. Strict tenant/RBAC isolation via metadata filtering (`tenant_id`, `clearance`).
  2. Hybrid search: users ask natural questions (*"how to block container privilege escalation"*) and search exact IDs (*`CVE-2024-3094`*, *`CAP_SYS_ADMIN`*).
  3. Self-hosted inside the company's Kubernetes cluster (sensitive security docs cannot leave the VPC).
  4. Fast retrieval (under ~30 ms p95).

### Comparison

| Feature | **Qdrant** | **pgvector (PostgreSQL)** | **Milvus** | **Pinecone** |
| :--- | :--- | :--- | :--- | :--- |
| **Hosting** | Self-hosted (Docker/K8s) or Cloud | Self-hosted (Postgres extension) | Distributed K8s cluster | Managed SaaS |
| **Hybrid Search** | Native (Dense + Sparse) | Postgres `tsvector`/BM25 + `pgvector` | Native | Native |
| **Filtered Search** | Very fast (filter-aware HNSW) | Good under ~1M rows; needs tuning at scale | Very fast | Very fast |
| **Ops Overhead** | Low (single Rust binary / StatefulSet) | Very low if Postgres already exists | High (`etcd`, `MinIO`, etc.) | None (managed) |
| **VPC Privacy** | Full control | Full control | Full control | SaaS by default |

### Choice: **Qdrant**
I would pick **Qdrant** for this problem for three practical reasons:
1. **Filter-aware HNSW**: Every query here requires `tenant_id` and role filters. Standard post-filtering hurts recall when a tenant only owns a small slice of the data, whereas Qdrant handles filtered HNSW natively with low latency.
2. **Native Hybrid Search & Quantization**: It supports dense + sparse vectors in one collection (good for mixing natural language with exact CVE IDs) and scalar quantization to cut memory usage inside K8s.
3. **Simple K8s Deployment**: It runs as a clean StatefulSet without Milvus's extra moving parts, while keeping all data inside our private VPC (which rules out standard Pinecone SaaS).

*(If the dataset stays smaller and we already rely on PostgreSQL for user/audit tables, like in my `RAG-Chatbot` project, `pgvector` + Postgres BM25 is a solid choice so we only manage one database.)*

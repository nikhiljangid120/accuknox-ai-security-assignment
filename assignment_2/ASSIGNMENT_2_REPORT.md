# Assignment 2 — AI/LLM Architecture & Vector Databases

**Candidate**: Nikhil Jangid (`nikhiljangid343@gmail.com`)  
**Role**: AI Security Engineer Trainee — AccuKnox  

---

## 1. Self-Rating (A / B / C Scale)

> Scale: **A** = Can code independently | **B** = Can code under supervision | **C** = Little or no understanding

| Domain | Rating | Grounded Justification |
| :--- | :---: | :--- |
| **LLM** | **A** | Independently built production RAG pipelines (`pgvector` + BM25, SSE streaming, similarity-threshold hallucination gating) and an Agentic Unified MCP Gateway orchestrating 31 tools with RBAC and audit logging. |
| **AI** | **A** | Designed and shipped end-to-end agentic tool-calling workflows, adaptive learning systems (IEEE SEISAE 2026), and automated AI code analysis tools. |
| **ML** | **B** | Strong applied understanding of vector embeddings (384-dim), cosine/dot-product similarity, ranking/hybrid scoring, and evaluation metrics; can implement and tune classical ML pipelines with supervision. |
| **Deep Learning** | **B** | Experienced integrating and evaluating pre-trained transformer and embedding models; can implement or fine-tune custom neural architectures in PyTorch under supervision. |

---

## 2. Key Architectural Components of an LLM-Based Chatbot

Building a production-grade, **security-aware** LLM chatbot requires separating concerns across six layers—moving beyond a naive "prompt → LLM API" wrapper:

```mermaid
flowchart TB
    User([User / Client UI - SSE Stream]) --> Gateway[1. API Gateway & Auth / RBAC]
    Gateway --> GuardIn[2. Input Guardrails & AI DLP<br/>Prompt Injection + PII Redaction]
    GuardIn --> Orchestrator[3. Orchestrator / Agent Router<br/>Memory + Intent + Tool Policy]
    
    Orchestrator --> Retriever[4. Hybrid Retrieval Engine]
    Retriever --> VDB[(Vector DB: Dense Embeddings)]
    Retriever --> KDB[(Keyword Index: BM25)]
    
    Orchestrator --> MCP[5. MCP Tool Gateway<br/>Scoped API Keys + Schema Validation]
    
    VDB --> Context[Context Assembler & Reranker<br/>Similarity Threshold Gate]
    KDB --> Context
    Context --> LLM[6. LLM Inference / Router<br/>System Prompt + Citations]
    MCP --> LLM
    
    LLM --> GuardOut[7. Output Guardrails & DLP<br/>Secret Leak Check + Grounding]
    GuardOut --> User
    Orchestrator --> Audit[(8. Observability & Audit DB<br/>Latency, Tokens, Tool Logs)]
```

### Component Breakdown

| Layer | Purpose | Key Engineering Considerations |
| :--- | :--- | :--- |
| **1. Ingestion & Indexing Pipeline** | Parses PDFs/docs, chunks text (e.g., semantic or fixed-window with overlap), generates embeddings, and attaches RBAC/tenant metadata. | Bad chunking destroys retrieval precision regardless of how strong the LLM is. |
| **2. Input Guardrails & AI DLP** | Screens prompts for jailbreaks/prompt injection and redacts PII, credentials, or API keys before data leaves the trust boundary. | Critical for enterprise/SOC environments where users paste sensitive logs or config files. |
| **3. Conversation Memory & Orchestrator** | Manages sliding-window or summarized chat history, resolves coreferences, and decides between direct answer, RAG lookup, or tool invocation. | Prevents token bloat and keeps multi-turn context deterministic. |
| **4. Hybrid Retrieval + Thresholding** | Combines dense semantic search (vector similarity) with sparse keyword search (BM25/TF-IDF) and applies a minimum similarity threshold. | Pure vector search misses exact identifiers (e.g., CVE IDs, error codes); thresholding prevents feeding irrelevant noise that causes hallucinations. |
| **5. Tool Execution Layer (MCP)** | Connects the LLM to external APIs/databases via structured schemas with least-privilege RBAC and per-call validation. | Must treat LLM-generated tool arguments as untrusted input. |
| **6. LLM Inference & Streaming (SSE)** | Routes requests to the appropriate model (latency vs. reasoning cost) and streams tokens via Server-Sent Events (SSE) with inline source citations. | Reduces perceived Time-To-First-Token (TTFT) and enables verifiable answers. |
| **7. Output Guardrails & Observability** | Checks responses for leaked secrets/policy violations and logs token usage, retrieval scores, and tool latencies for continuous evaluation. | Enables auditability and regression testing over time. |

---

## 3. Vector Databases & Selection for a Hypothetical Problem

### What is a Vector Database?
A **vector database** stores high-dimensional numerical representations (**embeddings**, e.g., 384 to 1536 floats) alongside structured metadata and raw text payloads, and executes fast **Approximate Nearest Neighbor (ANN)** similarity search.

Unlike traditional B-tree indexes (optimized for exact or range matches on scalars), vector databases use specialized index structures such as:
* **HNSW (Hierarchical Navigable Small World)**: Multi-layer proximity graph offering sub-10ms query latency and high recall, at the cost of higher RAM usage.
* **IVF-PQ (Inverted File with Product Quantization)**: Partitions vector space into clusters and compresses vectors to reduce memory footprint for billion-scale datasets.

Similarity is typically computed via **Cosine Similarity**, **Dot Product**, or **Euclidean (L2) Distance**, combined with **metadata filtering** (pre-filtering or single-stage filtered HNSW) so queries respect tenant, role, or timestamp boundaries.

---

### Hypothetical Problem Definition
> **Problem**: *Multi-Tenant Enterprise Security & Policy RAG Assistant*  
> An organization needs an internal AI assistant that queries **500,000+ security documents** (SOC runbooks, Kubernetes KubeArmor policies, incident postmortems, and CVE advisories).  
> **Hard Constraints**:
> 1. **Strict RBAC / Multi-Tenancy**: Engineers in Tenant A must never retrieve Tenant B's incident reports (metadata-filtered search).
> 2. **Hybrid Precision**: Queries contain both natural language (*"how do we block lateral movement in K8s?"*) and exact tokens (*`CVE-2024-3094`*, *`CAP_SYS_ADMIN`*).
> 3. **Data Residency**: Must run self-hosted inside the company’s Kubernetes VPC (no sending raw security policies to a multi-tenant SaaS vector cloud).
> 4. **Low Latency**: p95 retrieval under 30 ms.

### Candidate Comparison

| Criterion | **Qdrant** | **pgvector (PostgreSQL)** | **Milvus** | **Pinecone** |
| :--- | :--- | :--- | :--- | :--- |
| **Deployment** | Self-hosted (Docker/K8s) or Cloud | Self-hosted (extends existing Postgres) | Distributed K8s cluster (heavy ops) | Managed SaaS only |
| **Native Hybrid Search** | Yes (Dense + Sparse/SPLADE + RRF) | Yes (via `pgvector` + Postgres `tsvector`/BM25) | Yes | Yes |
| **Filtered ANN Performance** | **Excellent** (filterable HNSW payload index) | Good at <1M rows; post-filter/index tuning needed at scale | Excellent | Excellent |
| **Operational Complexity** | **Low** (single Rust binary / K8s Helm) | **Very Low** (if Postgres is already running) | High (etcd, MinIO, Pulsar/Kafka) | Zero (managed) |
| **VPC / Data Residency** | Full control | Full control | Full control | Limited (requires Enterprise BYOC) |

### Decision & Justification: **Qdrant** *(with `pgvector` as the pragmatic starter alternative)*

For this specific security RAG problem, I would select **Qdrant** for three concrete reasons:
1. **Filterable HNSW for Strict RBAC**: In security workloads, metadata filters (`tenant_id`, `clearance_level`) are mandatory on every query. Naive post-filtering can drop recall to near zero when a tenant owns only 2% of the index; Qdrant’s **filter-aware HNSW graph** maintains high recall and <20 ms p95 latency under strict RBAC predicates.
2. **Native Hybrid (Dense + Sparse) + Quantization**: Qdrant natively supports dense semantic vectors alongside sparse keyword vectors for exact CVE/syscall matching, plus **scalar/binary quantization** to cut RAM usage by 4–32x inside a K8s cluster.
3. **Kubernetes-Native Simplicity**: Written in Rust, Qdrant deploys cleanly as a single `StatefulSet` in K3s/K8s without Milvus’s heavy external dependencies (`etcd`, `MinIO`), while keeping 100% of sensitive security policies inside the private VPC (which rules out standard Pinecone SaaS).

*(Note: If the dataset stays under ~500k vectors and the team already relies on PostgreSQL for ACID transactional joins with user/audit tables—as in my `RAG-Chatbot` project—**`pgvector` + PostgreSQL BM25** is a strong alternative to avoid operating a second database.)*

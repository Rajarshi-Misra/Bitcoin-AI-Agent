# Bitcoin AI Agent — Structured Learning Roadmap

---

# Phase 1 — Agentic Framework Depth (Weeks 1–4)

## Current System

```
User → RAG → LLM → Response
```

## Target Architecture

```
User → Planner → Tool Router → Tools → Memory → Response Synthesizer
```

---

## 1. Refactor into Explicit Agent Architecture

### Core Agent Components

#### Planner

Determines query type:

- Price query  
- Knowledge base query  
- Multi-step reasoning  
- Tool-requiring action  

---

#### Tool Registry

- `get_bitcoin_price`
- `search_whitepaper`
- `conversation_memory`

---

#### Memory Design

**Short-term memory**
- Conversation context compression  
- Rolling window summarization  

**Long-term memory**
- Vector database (pgvector)  
- Retrieval-based context injection  

---

### Required Additions

- Function-calling interface  
- Tool execution abstraction layer  
- Structured JSON output validation  
- Error handling and fallback logic  

---

### Implementation Constraint

Do **not** immediately adopt a framework.

Instead:

1. Implement minimal orchestration manually.
2. Explicitly model:
   - State transitions  
   - Tool invocation  
   - Failure recovery  
3. After manual implementation, compare with:
   - LangGraph (stateful graphs)  
   - LlamaIndex Agents  
   - CrewAI (multi-agent orchestration)  

Goal: understand orchestration mechanics rather than APIs.

---

## 2. Introduce Multi-Agent Pattern

### Agent Split

- Price Agent  
- Knowledge Agent  
- Summarizer Agent  

Add:

```
Router → dispatch → specialized agent → response
```

---

### Metrics to Measure

- Routing accuracy  
- Latency impact  
- Token cost  

---

# Phase 2 — MLOps + SLM Management (Weeks 5–8)

Shift focus from features to lifecycle management.

---

## 1. Model Observability

### Add Structured Logging

Capture:

- Prompt  
- Model response  
- Latency  
- Token usage  
- Tool calls  

Store in PostgreSQL.

---

### Weekly Metrics

- Average latency  
- Tool call rate  
- Hallucination proxy (manual review sample)  

Outcome: operational visibility into model behavior.

---

## 2. Replace Hosted LLaMA API with Local SLM

### Candidate Models

- Mistral 7B  
- Phi-3  
- TinyLlama  

### Deployment Options

- vLLM  
- Ollama  
- TGI  

---

### Comparison Table

| Model | Avg Latency | Tokens/sec | RAM Usage | Quality Rating |
|--------|-------------|------------|------------|----------------|

Evaluate:

- Response quality  
- Throughput  
- Cost  
- Hardware footprint  

---

## 3. Build Offline Evaluation Pipeline

### Dataset

100 curated Bitcoin questions:

- Price queries  
- Conceptual questions  
- Adversarial prompts  

---

### Script

`evaluate.py`

---

### Metrics

- Exact match (price formatting)  
- BLEU / ROUGE (knowledge answers)  
- Human rating (manual)  

Outcome:

- Reproducible evaluation  
- Model comparison  
- RAG tuning capability  

---

## 4. Add CI/CD

### GitHub Actions

Run on PR:

- Unit tests  
- Lint  
- Evaluation script  

---

### Additional Requirements

- Dockerized deployment  
- Versioned model configuration  

---

# Phase 3 — Core ML Algorithms (Weeks 9–12)

Introduce classical ML rigor into the system.

---

## 1. Rebuild Embedding Pipeline Manually

Replace black-box embedding usage.

### Study

- Cosine similarity  
- Vector normalization  
- Nearest neighbor search  

### Implement

- Manual similarity scoring  
- Basic ANN comparison  
- Benchmark against pgvector index  

---

### Learning Outcomes

- Linear algebra foundations  
- Similarity search theory  
- ANN trade-offs  

---

## 2. Implement Intent Classifier

### Model Options

- Logistic regression  
- Small transformer fine-tune  

### Training Data

Labeled queries:

- Price  
- Knowledge  
- Meta  

---

### Compare

- Rule-based routing  
- ML-based routing  

---

### Evaluate

- Train/test split  
- Confusion matrix  
- Overfitting behavior  

---

## 3. Optional: Fine-Tune Small Model (Advanced)

### Model

- Phi-3 or Mistral 7B (LoRA)  

### Dataset

Structured Bitcoin Q&A from whitepaper.

---

### Evaluate

- Pre-finetune vs post-finetune  
- Reduction in retrieval dependency  
- Hallucination changes  

---

### Learning Outcomes

- Parameter-efficient fine-tuning  
- Catastrophic forgetting  
- Dataset curation impact  

---

# Weekly Allocation (5 Hours Constraint)

## Recommended Weekly Template

- 2 hours implementation  
- 1 hour reading (papers/docs)  
- 1 hour benchmarking/testing  
- 1 hour documentation  

Constraint: no feature creep.

---

# Depth Over Breadth Rules

1. Implement minimal version before integrating frameworks.  
2. Always benchmark before and after changes.  
3. Maintain `metrics.md` in repository.  
4. Maintain a decision log:
   - Tool routing changes  
   - Model swaps  
   - Metric selection rationale  

---

# Final Architecture After 12 Weeks

- Modular agent orchestration  
- Multi-agent routing  
- Structured tool execution  
- Observability logging  
- Local SLM deployment  
- Offline evaluation pipeline  
- Intent classifier  
- Optional fine-tuned model  
- CI/CD automation  

---

# Outcome Mapping

| Goal | Achieved Through |
|-------|------------------|
| Agentic Framework Depth | Manual orchestration + framework comparison |
| MLOps + SLM Management | Evaluation, monitoring, deployment lifecycle |
| Core ML Algorithms | Embeddings, classifiers, fine-tuning |
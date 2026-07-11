# Multi-AI Router — April 2026 (FinOps Edition)

**Deterministic, transparent, and production-ready multi-model LLM routing with built-in FinOps and cost-aware policies.**

This repository implements a professional-grade routing framework designed for regulated environments (fintech, healthcare, enterprise). It was built as part of the thinking shared in ["The Aftermath of the 25-Day Model War"](https://www.linkedin.com/pulse/aftermath-25-day-model-war-tim-poschel-swpwe/).

**Copyright © 2026 Timothy Poschel**  
Fractional Chief Architect | AI Systems & Governance

---

## Why This Exists

Most teams either:
- Hardcode a single model, or
- Use naive round-robin / cheapest-model logic.

This router brings **deterministic policy-driven routing** with full auditability, explainability, **and cost control**.

---

## Architecture

```mermaid
flowchart TD
    A[User Query] --> B[Task Detection]
    B --> C[Policy Engine]
    C --> D{Match Rule?}
    D -->|Yes| E[Select Provider + Model]
    D -->|No| F[Default Rule]
    E --> G[Security Layer]
    F --> G
    G --> H[Provider Abstraction]
    H --> I[Anthropic / xAI / ...]
    I --> J[Response + Audit Log + FinOps]
    J --> K[SharedContext Updated]
```

### Core Components

| Component          | Responsibility                              | Key File                  |
|--------------------|---------------------------------------------|---------------------------|
| **Policy Engine**  | YAML-driven deterministic routing (task + cost) | `config/routing_policy.yaml` |
| **Task Detection** | Simple but effective heuristic classifier   | `router/core.py`          |
| **Router Core**    | Orchestrates routing + confidence scoring   | `router/core.py`          |
| **Provider Layer** | Clean abstraction over LiteLLM              | `router/providers/`       |
| **Security**       | Prompt injection guard + PII (optional)     | `router/security/`        |
| **Context**        | Portable conversation state                 | `router/context.py`       |
| **Audit**          | JSONL decision logging                      | `router/audit/`           |
| **FinOps**         | Real-time cost tracking & spend analytics   | `router/finops/`          |

---

## Key Features

- **Deterministic routing** via YAML policy (no magic)
- **Confidence scoring** on every routing decision
- **Full transparency** — every decision is explainable
- **Auto task detection** (coding / research / general)
- **Portable context** across providers
- **Security guardrails** (prompt injection + optional PII)
- **Audit logging** for compliance
- **FinOps Integration** — automatic cost tracking (LiteLLM) + preloaded July 2026 benchmarks
- **Cost-aware policies** — route based on `task_type` **and/or** `max_cost_usd`
- **Clean provider abstraction** (easy to add new models)

---

## Cost-Aware Routing (New)

Rules in `config/routing_policy.yaml` can now include cost conditions:

```yaml
rules:
  - id: cost_optimized_research
    priority: 15
    conditions:
      task_type: ["research"]
      max_cost_usd: 0.35          # ← Cost-aware condition
    route_to: google
    model: gemini-3.1-pro
    rationale: "Cost-effective research under $0.35 per task"
```

**How it works:**
- The router compares the model's benchmark cost against `max_cost_usd`.
- Rules that stay under the limit get a confidence boost.
- Rules that exceed it are penalized.
- This keeps routing fully deterministic while optimizing for cost.

You can combine `task_type` and `max_cost_usd` freely.

---

## FinOps

Every routing decision logs:
- Actual token usage & cost (via LiteLLM)
- Reference benchmark cost per task
- Spend data is written to `finops/spend.jsonl`

View live summaries in the Streamlit UI.

---

## Quick Start

```bash
git clone <your-repo>
cd multi-ai-router
cp .env.example .env
# Add your API keys
pip install -e ".[all]"
streamlit run streamlit_app.py
```

Then try queries like:
- "Write a Python function to..."
- "Explain the difference between RAG and fine-tuning"
- "Research the latest developments in..."

---

## Routing Transparency Example

```
Detected Task Type: research
Matched Rule: cost_optimized_research
Selected Provider: google
Selected Model: gemini-3.1-pro
Rationale: Cost-effective research under $0.35 per task
Confidence: 89%
Cost: $0.021 (ref benchmark: $0.29)
```

---

## Configuration

Routing behavior is controlled entirely through `config/routing_policy.yaml`.

---

## Security

The router includes an optional security layer (unchanged from previous versions).

---

## Use Cases

Especially valuable in regulated industries, enterprise platforms, and any team that needs both performance **and** cost governance.

---

## Author

**Timothy Poschel**  
Fractional Chief Architect specializing in AI systems, governance, and regulated environments.

- LinkedIn: [timposchel](https://www.linkedin.com/in/timposchel)

---

## License

Apache 2.0

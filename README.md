# Multi-AI Router — April 2026

**Deterministic, transparent, and production-ready multi-model LLM routing.**

This repository implements a professional-grade routing framework designed for regulated environments (fintech, healthcare, enterprise). It was built as part of the thinking shared in ["The Aftermath of the 25-Day Model War"](https://www.linkedin.com/pulse/aftermath-25-day-model-war-tim-poschel-swpwe/).

**Copyright © 2026 Timothy Poschel**  
Fractional Chief Architect | AI Systems & Governance

---

## Why This Exists

Most teams either:
- Hardcode a single model, or
- Use naive round-robin / cheapest-model logic.

This router brings **deterministic policy-driven routing** with full auditability and explainability — exactly what regulated environments need.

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
    I --> J[Response + Audit Log]
    J --> K[SharedContext Updated]
```

### Core Components

| Component          | Responsibility                              | Key File                  |
|--------------------|---------------------------------------------|---------------------------|
| **Policy Engine**  | YAML-driven deterministic routing           | `config/routing_policy.yaml` |
| **Task Detection** | Simple but effective heuristic classifier   | `router/core.py`          |
| **Router Core**    | Orchestrates routing + confidence scoring   | `router/core.py`          |
| **Provider Layer** | Clean abstraction over LiteLLM              | `router/providers/`       |
| **Security**       | Prompt injection guard + PII (optional)     | `router/security/`        |
| **Context**        | Portable conversation state                 | `router/context.py`       |
| **Audit**          | JSONL decision logging                      | `router/audit/`           |

---

## Key Features

- **Deterministic routing** via YAML policy (no magic)
- **Confidence scoring** on every routing decision
- **Full transparency** — every decision is explainable
- **Auto task detection** (coding / research / general)
- **Portable context** across providers
- **Security guardrails** (prompt injection + optional PII)
- **Audit logging** for compliance
- **Clean provider abstraction** (easy to add new models)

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

The router will automatically detect the task type, choose the best model, and show you the full routing decision with confidence.

---

## Routing Transparency Example

When you route a query, you get a full explanation:

```
Detected Task Type: coding
Matched Rule: complex_coding
Priority: 10
Selected Provider: anthropic
Selected Model: claude-4.6-opus
Rationale: Best for complex coding and agentic workflows
Confidence: 92%
```

This level of explainability is critical for regulated environments and for building trust with stakeholders.

---

## Configuration

Routing behavior is controlled entirely through `config/routing_policy.yaml`. Example:

```yaml
rules:
  - id: complex_coding
    priority: 10
    conditions:
      task_type: ["coding", "agentic"]
    route_to: anthropic
    model: claude-4.6-opus
    rationale: "Best for complex coding and agentic workflows"
```

You can easily add new rules, change priorities, or route to different providers/models without touching code.

---

## Security

The router includes an optional security layer:

- Prompt injection / jailbreak detection via `llm-guard`
- PII redaction (disabled by default to avoid heavy dependencies)
- Fail-open design (security issues never break routing)

Security can be disabled or customized easily.

---

## Use Cases

This pattern is especially valuable in:

- **Regulated industries** (fintech, healthcare, legal)
- **Enterprise AI platforms** needing audit trails
- **Multi-tenant systems** requiring cost/performance optimization
- **Teams** that want to avoid vendor lock-in while maintaining governance

---

## Author

**Timothy Poschel**  
Fractional Chief Architect specializing in AI systems, governance, and regulated environments.

- LinkedIn: [timposchel](https://www.linkedin.com/in/timposchel)
- Focus: Building production-grade AI infrastructure that executives and regulators can trust.

---

## License

Apache 2.0

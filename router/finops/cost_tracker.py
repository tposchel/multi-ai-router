import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any
import litellm
from litellm import completion_cost

# Preloaded benchmark costs (July 2026 chart - weighted avg per Index task)
MODEL_COST_REFERENCE = {
    "claude-4.6-opus": 1.80,
    "claude-4.6-sonnet": 2.29,
    "claude-4.5-haiku": 0.24,
    "grok-4": 0.16,
    "gemini-3.1-pro": 0.29,
    "gemini-3.5-flash": 0.59,
    "gpt-5.5": 1.03,
    "mistral-medium-3.5": 1.20,
    "default": 0.50
}

class FinOpsTracker:
    def __init__(self, path: str = "finops/spend.jsonl"):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def log_spend(self, record: Dict[str, Any]):
        record["ts"] = datetime.utcnow().isoformat()
        record["total_cost_usd"] = float(record.get("total_cost_usd", 0))
        record["ref_cost_per_task"] = MODEL_COST_REFERENCE.get(
            record.get("model", ""), MODEL_COST_REFERENCE["default"]
        )
        with open(self.path, "a") as f:
            f.write(json.dumps(record) + "\n")

    def estimate_cost(self, model: str, prompt: str, estimated_output_tokens: int = 500) -> float:
        try:
            return completion_cost(
                model=model,
                prompt=prompt,
                completion=" " * estimated_output_tokens
            )
        except:
            return MODEL_COST_REFERENCE.get(model, MODEL_COST_REFERENCE["default"]) * 0.1

    def get_spend_summary(self) -> Dict:
        if not self.path.exists():
            return {"total_spend": 0.0, "calls": 0, "avg_cost": 0.0}
        total = 0.0
        calls = 0
        with open(self.path) as f:
            for line in f:
                try:
                    data = json.loads(line)
                    total += data.get("total_cost_usd", 0)
                    calls += 1
                except:
                    pass
        return {
            "total_spend": round(total, 4),
            "calls": calls,
            "avg_cost": round(total / calls, 4) if calls else 0.0
        }

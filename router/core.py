from __future__ import annotations
from typing import Any, Dict, List, Optional, Tuple
import yaml

from .providers.base import AbstractProvider
from .audit.log import AuditLogger
from .security.guardrails import SecurityGuard
from .security.redaction import PIIGuard
from .context import SharedContext
from .finops.cost_tracker import FinOpsTracker, MODEL_COST_REFERENCE


class MultiAIRouter:
    def __init__(self, policy_path: str = "config/routing_policy.yaml"):
        with open(policy_path) as f:
            self.policy = yaml.safe_load(f)
        self.providers = {}
        self.audit = AuditLogger()
        self.finops = FinOpsTracker()

        try:
            self.security = SecurityGuard()
            self.pii = PIIGuard()
        except Exception:
            self.security = None
            self.pii = None

    def register_provider(self, name, provider):
        self.providers[name] = provider

    async def route(
        self,
        context,
        prompt: str,
        task_type: str = "general",
        provider_override: Optional[str] = None
    ) -> Tuple[str, SharedContext, Dict, float]:
        """Returns (response, updated_context, rule, confidence)"""
        if self.security:
            try:
                await self.security.validate(prompt)
            except Exception:
                pass

        redacted = prompt
        if self.pii:
            try:
                redacted = await self.pii.redact(prompt)
            except Exception:
                pass

        if provider_override and provider_override in self.providers:
            provider_name = provider_override
            rule = {
                "id": "manual_override",
                "priority": 0,
                "conditions": {},
                "route_to": provider_override,
                "model": self._get_default_model(provider_override),
                "rationale": "Manually selected by user"
            }
            confidence = 1.0
        else:
            rule, confidence = self._find_rule_with_confidence(task_type)
            provider_name = rule["route_to"]

        if provider_name not in self.providers:
            raise ValueError(f"Provider '{provider_name}' not registered")

        provider = self.providers[provider_name]
        model = rule.get("model", self._get_default_model(provider_name))

        decision = {
            "rule_matched": rule,
            "provider": provider_name,
            "model": model,
            "task_type": task_type,
            "confidence": confidence
        }
        context.routing_history.append(decision)

        # Route and track cost (FinOps)
        response, updated, usage = await provider.complete(context, redacted, model=model)

        spend_record = {
            **decision,
            **usage,
            "prompt": prompt[:200] + "..." if len(prompt) > 200 else prompt,
        }
        self.finops.log_spend(spend_record)

        return response, updated, rule, confidence

    def _find_rule_with_confidence(self, task_type: str):
        best_rule = None
        best_confidence = 0.0

        for rule in sorted(self.policy.get("rules", []), key=lambda r: r.get("priority", 999)):
            conditions = rule.get("conditions", {})
            confidence = self._calculate_confidence(conditions, task_type, rule)

            if confidence > best_confidence:
                best_confidence = confidence
                best_rule = rule

        if best_rule is None:
            best_rule = self.policy["rules"][-1]
            best_confidence = 0.65

        return best_rule, round(best_confidence, 2)

    def _calculate_confidence(self, conditions: Dict, task_type: str, rule: Dict) -> float:
        if not conditions:
            return 0.65
        confidence = 0.78
        if "task_type" in conditions and task_type in conditions["task_type"]:
            confidence += 0.12
        if rule.get("priority", 999) < 50:
            confidence += 0.06

        # Cost-aware policy support
        if "max_cost_usd" in conditions:
            model = rule.get("model", "")
            estimated = MODEL_COST_REFERENCE.get(model, MODEL_COST_REFERENCE["default"])
            max_cost = conditions["max_cost_usd"]
            if estimated <= max_cost:
                confidence += 0.10
            else:
                confidence -= 0.15

        return min(max(confidence, 0.1), 0.97)

    def detect_task_type(self, query: str) -> str:
        q = query.lower()
        if any(kw in q for kw in ["code", "function", "bug", "implement", "debug", "python"]):
            return "coding"
        if any(kw in q for kw in ["research", "explain", "compare", "difference", "what is", "analyze"]):
            return "research"
        return "general"

    def _get_default_model(self, provider: str) -> str:
        defaults = {"anthropic": "claude-4.6-sonnet", "xai": "grok-4"}
        return defaults.get(provider, "claude-4.6-sonnet")
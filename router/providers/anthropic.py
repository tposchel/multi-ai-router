import os
import litellm
from .base import AbstractProvider
from ..context import SharedContext


class AnthropicProvider(AbstractProvider):
    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY")

    async def complete(self, context: SharedContext, prompt: str, model: str):
        messages = context.messages + [{"role": "user", "content": prompt}]
        resp = litellm.completion(model=f"anthropic/{model}", messages=messages, api_key=self.api_key)
        text = resp.choices[0].message.content
        context.add_message("user", prompt)
        context.add_message("assistant", text)

        # Extract usage for FinOps
        usage = {
            "prompt_tokens": getattr(resp.usage, "prompt_tokens", 0),
            "completion_tokens": getattr(resp.usage, "completion_tokens", 0),
            "total_tokens": getattr(resp.usage, "total_tokens", 0),
            "model": f"anthropic/{model}",
            "cost_usd": litellm.completion_cost(completion_response=resp) if hasattr(litellm, 'completion_cost') else 0.0
        }
        return text, context, usage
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
        return text, context
import asyncio
from llm_guard import scan_prompt
from llm_guard.input_scanners import PromptInjection


class SecurityGuard:
    def __init__(self):
        self.scanners = [PromptInjection(threshold=0.85)]

    async def validate(self, prompt: str):
        if isinstance(prompt, (list, tuple)):
            prompt = " ".join(str(p) for p in prompt)
        if not isinstance(prompt, str):
            prompt = str(prompt)
        try:
            result = await asyncio.to_thread(scan_prompt, prompt, self.scanners)
            if result.get("is_blocked"):
                raise RuntimeError("Security blocked")
        except Exception:
            pass
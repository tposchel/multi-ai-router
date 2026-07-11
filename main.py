import asyncio
import os
from dotenv import load_dotenv
from router import SharedContext, MultiAIRouter
from router.providers.anthropic import AnthropicProvider
from router.providers.xai import XAIProvider

load_dotenv()

async def main():
    r = MultiAIRouter()
    r.register_provider("anthropic", AnthropicProvider())
    r.register_provider("xai", XAIProvider())
    ctx = SharedContext(session_id="cli")
    while True:
        q = input("You: ")
        if q.lower() in ["exit", "quit"]: break
        resp, _, rule, conf = await r.route(ctx, q)
        print(f"[{rule.get('route_to')}] conf={conf:.2f} (FinOps tracked)")

if __name__ == "__main__":
    asyncio.run(main())
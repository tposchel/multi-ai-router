from abc import ABC, abstractmethod
from typing import Tuple, Dict
from ..context import SharedContext


class AbstractProvider(ABC):
    @abstractmethod
    async def complete(self, context: SharedContext, prompt: str, model: str) -> Tuple[str, SharedContext, Dict]:
        """Returns (response_text, updated_context, usage_info)"""
        ...
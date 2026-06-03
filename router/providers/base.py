from abc import ABC, abstractmethod
from typing import Tuple
from ..context import SharedContext


class AbstractProvider(ABC):
    @abstractmethod
    async def complete(self, context: SharedContext, prompt: str, model: str) -> Tuple[str, SharedContext]:
        ...
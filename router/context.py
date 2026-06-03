from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class SharedContext:
    session_id: str
    messages: List[Dict[str, str]] = field(default_factory=list)
    routing_history: List[Dict[str, Any]] = field(default_factory=list)

    def add_message(self, role: str, content: str):
        self.messages.append({"role": role, "content": content})
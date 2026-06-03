import json
from datetime import datetime
from pathlib import Path


class AuditLogger:
    def __init__(self, path: str = "audit/routing.jsonl"):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def log(self, record: dict):
        record["ts"] = datetime.utcnow().isoformat()
        with open(self.path, "a") as f:
            f.write(json.dumps(record) + "\n")
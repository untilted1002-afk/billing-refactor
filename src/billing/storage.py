import json
from pathlib import Path
from typing import Protocol

from .models import BillingRecord


class RecordStorage(Protocol):
    def save(self, record: BillingRecord) -> None:
        """Persist a billing record."""


class JsonLineStorage:
    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)

    def save(self, record: BillingRecord) -> None:
        payload = {
            "customer": record.customer,
            "subtotal": float(record.subtotal),
            "discount": float(record.discount),
            "delivery": float(record.delivery),
            "tax": float(record.tax),
            "total": float(record.total),
        }
        with self.path.open("a", encoding="utf-8") as output:
            output.write(json.dumps(payload, ensure_ascii=False) + "\n")

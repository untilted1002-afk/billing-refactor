import json
from decimal import Decimal
from pathlib import Path

from billing.models import BillingRecord
from billing.storage import JsonLineStorage


def test_json_storage_appends_one_record(tmp_path: Path) -> None:
    path = tmp_path / "orders.json"
    record = BillingRecord(
        customer="vip",
        subtotal=Decimal("7100"),
        discount=Decimal("0.20"),
        delivery=Decimal("300"),
        tax=Decimal("1136"),
        total=Decimal("7116"),
    )

    JsonLineStorage(path).save(record)

    payload = json.loads(path.read_text(encoding="utf-8"))
    assert payload["customer"] == "vip"
    assert payload["total"] == 7116

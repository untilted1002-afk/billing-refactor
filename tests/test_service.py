from decimal import Decimal

import pytest

from billing.models import Item
from billing.service import BillingService


class MemoryStorage:
    def __init__(self) -> None:
        self.records: list[object] = []

    def save(self, record: object) -> None:
        self.records.append(record)


ITEMS = (
    Item("Keyboard", Decimal("3500"), 1),
    Item("Mouse", Decimal("1800"), 2),
)


def test_empty_order_is_rejected() -> None:
    with pytest.raises(ValueError, match="at least one item"):
        BillingService(MemoryStorage()).calculate([])


@pytest.mark.parametrize(
    ("customer_type", "promo", "expected_total"),
    [
        ("standard", None, Decimal("8820.00")),
        ("vip", None, Decimal("7116.00")),
        ("promo", "SALE2026", Decimal("7797.60")),
        ("bulk", None, Decimal("8820.00")),
        ("staff", None, Decimal("6664.00")),
    ],
)
def test_customer_totals(
    customer_type: str,
    promo: str | None,
    expected_total: Decimal,
) -> None:
    record = BillingService(MemoryStorage()).calculate(
        ITEMS,
        customer_type,
        promo,
    )
    assert record.subtotal == Decimal("7100")
    assert record.total == expected_total


@pytest.mark.parametrize(
    ("subtotal", "customer_type", "expected_delivery"),
    [
        (Decimal("5000"), "standard", Decimal("700")),
        (Decimal("5001"), "standard", Decimal("300")),
        (Decimal("10000"), "standard", Decimal("300")),
        (Decimal("10001"), "standard", Decimal("0")),
    ],
)
def test_delivery_boundaries(
    subtotal: Decimal,
    customer_type: str,
    expected_delivery: Decimal,
) -> None:
    storage = MemoryStorage()
    service = BillingService(storage)
    item = Item("Boundary", subtotal, 1)
    record = service.calculate((item,), customer_type)
    assert record.delivery == expected_delivery

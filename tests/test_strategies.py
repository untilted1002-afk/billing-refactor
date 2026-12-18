from decimal import Decimal

import pytest

from billing.models import Item
from billing.strategies import DiscountStrategyFactory


@pytest.mark.parametrize(
    ("customer_type", "subtotal", "promo", "expected"),
    [
        ("standard", Decimal("7100"), None, Decimal("0")),
        ("vip", Decimal("4999"), None, Decimal("0.15")),
        ("vip", Decimal("5000"), None, Decimal("0.20")),
        ("promo", Decimal("7100"), "SALE2026", Decimal("0.12")),
        ("promo", Decimal("7100"), "OTHER", Decimal("0")),
        ("staff", Decimal("7100"), None, Decimal("0.30")),
    ],
)
def test_discount_strategies(
    customer_type: str,
    subtotal: Decimal,
    promo: str | None,
    expected: Decimal,
) -> None:
    items = (Item("Keyboard", Decimal("100"), 1),)
    strategy = DiscountStrategyFactory().create(customer_type, promo)
    assert strategy.discount(subtotal, items) == expected


def test_bulk_discount_requires_five_items() -> None:
    items = tuple(Item(str(index), Decimal("100"), 1) for index in range(5))
    strategy = DiscountStrategyFactory().create("bulk")
    assert strategy.discount(Decimal("500"), items) == Decimal("0.10")


def test_unknown_customer_type_is_rejected() -> None:
    with pytest.raises(ValueError, match="unknown customer type"):
        DiscountStrategyFactory().create("corporate")

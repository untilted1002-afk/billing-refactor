import pytest

from billing.models import Item


def test_item_accepts_valid_values() -> None:
    item = Item("Keyboard", 3500, 1)
    assert item.name == "Keyboard"
    assert item.price == 3500
    assert item.quantity == 1


@pytest.mark.parametrize("price", [-1, -100])
def test_item_rejects_negative_price(price: int) -> None:
    with pytest.raises(ValueError, match="price"):
        Item("Keyboard", price, 1)


@pytest.mark.parametrize("quantity", [0, -1])
def test_item_rejects_non_positive_quantity(quantity: int) -> None:
    with pytest.raises(ValueError, match="quantity"):
        Item("Keyboard", 100, quantity)

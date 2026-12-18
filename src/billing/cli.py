from decimal import Decimal
from pathlib import Path

from .models import Item
from .service import BillingService
from .storage import JsonLineStorage


def run_cli() -> None:
    customer_type = input("Введите тариф (standard/vip/promo/bulk/staff): ").strip()
    items = (
        Item("Keyboard", Decimal("3500"), 1),
        Item("Mouse", Decimal("1800"), 2),
    )
    service = BillingService(JsonLineStorage(Path("orders_v2.json")))
    record = service.calculate(items, customer_type, "SALE2026")
    print(
        f"Клиент: {record.customer} | "
        f"Итого: {record.total:.2f} | "
        f"Скидка: {record.discount * 100:.0f}%"
    )


if __name__ == "__main__":
    run_cli()

from decimal import ROUND_HALF_UP, Decimal

from .models import BillingRecord, Item
from .storage import RecordStorage
from .strategies import DiscountStrategyFactory

TAX_RATE = Decimal("0.20")
FREE_DELIVERY_THRESHOLD = Decimal("10000")
LOW_DELIVERY_THRESHOLD = Decimal("5000")
PREMIUM_DELIVERY = Decimal("300")
STANDARD_DELIVERY = Decimal("700")


class BillingService:
    def __init__(
        self,
        storage: RecordStorage,
        strategy_factory: DiscountStrategyFactory | None = None,
    ) -> None:
        self.storage = storage
        self.strategy_factory = strategy_factory or DiscountStrategyFactory()

    def calculate(
        self,
        items: tuple[Item, ...] | list[Item],
        customer_type: str = "standard",
        promo: str | None = None,
    ) -> BillingRecord:
        if not items:
            raise ValueError("order must contain at least one item")

        item_tuple = tuple(items)
        subtotal = sum(
            (item.price * item.quantity for item in item_tuple),
            Decimal("0"),
        )
        strategy = self.strategy_factory.create(customer_type, promo)
        discount = strategy.discount(subtotal, item_tuple)
        discounted = subtotal * (Decimal("1") - discount)
        delivery = self._delivery(discounted)
        tax = discounted * TAX_RATE
        total = discounted + tax + delivery
        total = total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

        record = BillingRecord(
            customer=customer_type,
            subtotal=subtotal,
            discount=discount,
            delivery=delivery,
            tax=tax,
            total=total,
        )
        self.storage.save(record)
        return record

    @staticmethod
    def _delivery(discounted_subtotal: Decimal) -> Decimal:
        if discounted_subtotal > FREE_DELIVERY_THRESHOLD:
            return Decimal("0")
        if discounted_subtotal > LOW_DELIVERY_THRESHOLD:
            return PREMIUM_DELIVERY
        return STANDARD_DELIVERY

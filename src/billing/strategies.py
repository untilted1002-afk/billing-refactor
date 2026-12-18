from abc import ABC, abstractmethod
from decimal import Decimal

from .models import Item


class DiscountStrategy(ABC):
    @abstractmethod
    def discount(self, subtotal: Decimal, items: tuple[Item, ...]) -> Decimal:
        """Return discount as a decimal fraction."""


class StandardDiscount(DiscountStrategy):
    def discount(self, subtotal: Decimal, items: tuple[Item, ...]) -> Decimal:
        return Decimal("0")


class VipDiscount(DiscountStrategy):
    def discount(self, subtotal: Decimal, items: tuple[Item, ...]) -> Decimal:
        if subtotal >= Decimal("5000"):
            return Decimal("0.20")
        return Decimal("0.15")


class PromoDiscount(DiscountStrategy):
    def __init__(self, promo: str | None) -> None:
        self.promo = promo

    def discount(self, subtotal: Decimal, items: tuple[Item, ...]) -> Decimal:
        if self.promo == "SALE2026":
            return Decimal("0.12")
        return Decimal("0")


class BulkDiscount(DiscountStrategy):
    def discount(self, subtotal: Decimal, items: tuple[Item, ...]) -> Decimal:
        if len(items) >= 5:
            return Decimal("0.10")
        return Decimal("0")


class StaffDiscount(DiscountStrategy):
    def discount(self, subtotal: Decimal, items: tuple[Item, ...]) -> Decimal:
        return Decimal("0.30")


class DiscountStrategyFactory:
    def create(
        self,
        customer_type: str,
        promo: str | None = None,
    ) -> DiscountStrategy:
        strategies: dict[str, DiscountStrategy] = {
            "standard": StandardDiscount(),
            "vip": VipDiscount(),
            "promo": PromoDiscount(promo),
            "bulk": BulkDiscount(),
            "staff": StaffDiscount(),
        }
        if customer_type not in strategies:
            raise ValueError(f"unknown customer type: {customer_type}")
        return strategies[customer_type]

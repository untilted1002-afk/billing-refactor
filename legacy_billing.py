import json
import math
import os
import sys

# Глобальное состояние (проблема #7: нулевая тестируемость)
ORDERS_LOG = []
LAST_ERROR = ""
DEFAULT_TAX = 0.2


def process_billing_god_function(
    items,
    customer_type="standard",
    promo=None,
    history=[],  # проблема #5: изменяемый аргумент по умолчанию
    save_path="orders_v1.json",
):
    # проблема #1: God-функция (валидация, скидки, налоги, файл, CLI в одном месте)
    # проблема #6: нет type hints, старое форматирование, неиспользуемые импорты
    global LAST_ERROR
    unused_flag = 123

    if not items:
        print("Пустой заказ")
        return 0

    subtotal = 0
    for it in items:
        price = it.get("price", 0)
        qty = it.get("qty", 1)
        if price < 0 or qty <= 0:
            LAST_ERROR = "bad item"
            print("Ошибка в позиции: %s" % it)
            continue
        subtotal += price * qty

    # проблема #4: дублирование проверки/расчёта (повтор блока по сумме)
    check_sum = 0
    for it in items:
        p = it.get("price", 0)
        q = it.get("qty", 1)
        if p >= 0 and q > 0:
            check_sum += p * q

    if subtotal != check_sum:
        subtotal = check_sum

    # проблема #2: сложные ветвления (4+ веток if/elif/else)
    # проблема #3: магические числа и строки
    discount = 0.0
    if customer_type == "vip":
        if subtotal >= 5000:
            discount = 0.20
        else:
            discount = 0.15
    elif customer_type == "promo" and promo == "SALE2026":
        discount = 0.12
    elif customer_type == "bulk" and len(items) >= 5:
        discount = 0.10
    elif customer_type == "staff":
        discount = 0.30
    else:
        discount = 0.0

    discounted = subtotal * (1 - discount)

    # ещё один дублирующий кусок расчёта надбавки за доставку
    if discounted > 10000:
        delivery = 0
    elif discounted > 5000:
        delivery = 300
    else:
        delivery = 700

    tax = discounted * DEFAULT_TAX
    total = discounted + tax + delivery

    record = {
        "customer": customer_type,
        "subtotal": subtotal,
        "discount": discount,
        "delivery": delivery,
        "tax": tax,
        "total": round(total, 2),
    }
    history.append(record)
    ORDERS_LOG.append(record)

    # проблема #5: отсутствие контекстного менеджера with и голый except:
    try:
        f = open(save_path, "a", encoding="utf-8")
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
        f.close()
    except:
        LAST_ERROR = "write failed"
        print("Не удалось записать файл: {}".format(save_path))

    # проблема #7: жёсткая привязка к print()
    print(
        "Клиент: %s | Итого: %.2f | Скидка: %.0f%%"
        % (customer_type, total, discount * 100)
    )
    return total


def run_cli():
    # проблема #7: input() прямо в модуле логики
    raw = input("Введите тариф (standard/vip/promo/bulk/staff): ").strip()
    sample_items = [
        {"name": "Keyboard", "price": 3500, "qty": 1},
        {"name": "Mouse", "price": 1800, "qty": 2},
    ]
    res = process_billing_god_function(sample_items, customer_type=raw, promo="SALE2026")
    print("Результат расчёта:", res)


if __name__ == "__main__":
    run_cli()
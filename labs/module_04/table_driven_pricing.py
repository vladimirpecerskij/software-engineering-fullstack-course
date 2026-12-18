"""Модуль 4 (Стив Макконнелл, гл. 18): Ступенчатый табличный доступ вместо сложных if/elif."""

# Таблица ступенчатых тарифов: (верхняя_граница_суммы, базовая_комиссия, процентная_ставка)
FEE_TIERS = [
    (1_000.0,   5.0,  0.020),   # До 1 000: $5 + 2.0%
    (10_000.0,  15.0, 0.015),   # От 1 000 до 10 000: $15 + 1.5%
    (50_000.0,  50.0, 0.010),   # От 10 000 до 50 000: $50 + 1.0%
    (float("inf"), 100.0, 0.005),  # Свыше 50 000: $100 + 0.5%
]

def calculate_fee_table_driven(amount: float) -> float:
    """Расчёт комиссии через поиск по таблице (легко расширяется без правки логики)."""
    assert amount > 0, "Amount must be positive"
    for upper_limit, flat_fee, rate in FEE_TIERS:
        if amount <= upper_limit:
            return round(flat_fee + amount * rate, 2)
    raise AssertionError("Unreachable: infinity tier missing")

if __name__ == "__main__":
    for test_amount in (250.0, 5_000.0, 25_000.0, 120_000.0):
        print(f"Amount: ${test_amount:>9,.2f} -> Fee: ${calculate_fee_table_driven(test_amount):>7,.2f}")

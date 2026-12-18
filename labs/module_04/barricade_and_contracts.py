"""Модуль 4 (Стив Макконнелл, гл. 6 и 8): Баррикада валидации и контракты (предусловия/постусловия)."""
from dataclasses import dataclass

class ValidationError(ValueError):
    """Исключение уровня домена (гл. 8.4: правильный уровень абстракции)."""

@dataclass(frozen=True)
class CleanTransferRequest:
    """АТД проверенного перевода внутри безопасной зоны (инварианты гарантированы)."""
    from_account: str
    to_account: str
    amount_cents: int

class PaymentBarricade:
    """Внешняя баррикада: принимает сырые данные, стерилизует их и отсекает мусор (гл. 8.5)."""
    @staticmethod
    def sanitize(raw_payload: dict) -> CleanTransferRequest:
        src = str(raw_payload.get("from", "")).strip().upper()
        dst = str(raw_payload.get("to", "")).strip().upper()
        raw_amount = raw_payload.get("amount")

        if not src.startswith("ACC") or len(src) != 8:
            raise ValidationError(f"Invalid source account format: {src!r}")
        if not dst.startswith("ACC") or len(dst) != 8 or src == dst:
            raise ValidationError(f"Invalid destination account: {dst!r}")
        if not isinstance(raw_amount, (int, float)) or raw_amount <= 0:
            raise ValidationError(f"Amount must be positive, got: {raw_amount!r}")

        cents = round(raw_amount * 100)
        if cents > 100_000_00:
            raise ValidationError("Transfer exceeds single-operation limit ($100,000)")

        return CleanTransferRequest(from_account=src, to_account=dst, amount_cents=cents)

class CoreLedger:
    """Внутреннее ядро (за баррикадой): использует assert для проверки внутренних инвариантов."""
    def __init__(self, balances: dict[str, int]):
        self._balances = dict(balances)

    def execute_transfer(self, req: CleanTransferRequest) -> None:
        # Предусловия (гл. 8.2: данные уже прошли баррикаду)
        assert isinstance(req, CleanTransferRequest), "Bypassed PaymentBarricade!"
        assert req.amount_cents > 0, "Negative amount inside core ledger!"
        assert req.from_account in self._balances and req.to_account in self._balances

        total_before = sum(self._balances.values())
        if self._balances[req.from_account] < req.amount_cents:
            raise ValidationError("Insufficient funds")

        self._balances[req.from_account] -= req.amount_cents
        self._balances[req.to_account] += req.amount_cents

        # Постусловие: закон сохранения денег в системе
        assert sum(self._balances.values()) == total_before, "Ledger invariant violated!"

    def get_balance(self, account: str) -> int:
        return self._balances[account]

if __name__ == "__main__":
    ledger = CoreLedger({"ACC00001": 500_00, "ACC00002": 100_00})

    # 1. Валидный запрос через баррикаду
    clean_req = PaymentBarricade.sanitize({"from": " acc00001 ", "to": "acc00002", "amount": 125.50})
    ledger.execute_transfer(clean_req)
    print(f"[OK] Transfer succeeded. ACC00001={ledger.get_balance('ACC00001')}c, ACC00002={ledger.get_balance('ACC00002')}c")

    # 2. Попытка передать некорректные внешние данные
    for bad in [{"from": "BAD", "to": "ACC00002", "amount": 10}, {"from": "ACC00001", "to": "ACC00002", "amount": -50}]:
        try:
            PaymentBarricade.sanitize(bad)
        except ValidationError as err:
            print(f"[BLOCKED BY BARRICADE] {err}")

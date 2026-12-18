"""Модуль 6 (Проектирование архитектуры API, гл. 2-3): Contract Testing и API Gateway Rate Limiter."""
import time

class TokenBucketRateLimiter:
    """Алгоритм Token Bucket на уровне API Gateway (защита от всплесков и DoS, гл. 3)."""
    def __init__(self, capacity: int, refill_rate_per_sec: float):
        self.capacity = capacity
        self.refill_rate = refill_rate_per_sec
        self.buckets: dict[str, tuple[float, float]] = {}  # client_id -> (tokens, last_ts)

    def allow_request(self, client_id: str, now: float) -> bool:
        tokens, last_ts = self.buckets.get(client_id, (float(self.capacity), now))
        elapsed = max(0.0, now - last_ts)
        tokens = min(float(self.capacity), tokens + elapsed * self.refill_rate)
        if tokens >= 1.0:
            self.buckets[client_id] = (tokens - 1.0, now)
            return True
        self.buckets[client_id] = (tokens, now)
        return False

def verify_consumer_contract(provider_payload: dict, consumer_contract: dict[str, type]) -> list[str]:
    """Consumer-Driven Contract Test (гл. 2): проверяет, не сломал ли Provider ожидания Consumer."""
    errors = []
    for field, expected_type in consumer_contract.items():
        if field not in provider_payload:
            errors.append(f"BREAKING CHANGE: Missing required field '{field}'")
        elif not isinstance(provider_payload[field], expected_type):
            errors.append(
                f"BREAKING CHANGE: Field '{field}' expected {expected_type.__name__}, "
                f"got {type(provider_payload[field]).__name__}"
            )
    return errors

if __name__ == "__main__":
    # 1. Проверка API Gateway Rate Limiter (лимит 3 запроса, пополнение 1 запрос/сек)
    gw_limiter = TokenBucketRateLimiter(capacity=3, refill_rate_per_sec=1.0)
    t0 = 1000.0
    statuses = [200 if gw_limiter.allow_request("client-A", t0 + i * 0.1) else 429 for i in range(5)]
    print("API Gateway burst statuses (expect 3x200, 2x429):", statuses)

    # 2. Consumer-Driven Contract Verification
    attendee_consumer_contract = {"id": int, "full_name": str, "ticket_tier": str}
    v1_response = {"id": 42, "full_name": "Ivan Petrov", "ticket_tier": "VIP", "extra_field": True}
    v2_broken_response = {"id": "42", "name": "Ivan Petrov"}  # Изменили тип id и переименовали поле!

    print("Contract check v1 (additive change):", verify_consumer_contract(v1_response, attendee_consumer_contract))
    print("Contract check v2 (breaking change):", verify_consumer_contract(v2_broken_response, attendee_consumer_contract))

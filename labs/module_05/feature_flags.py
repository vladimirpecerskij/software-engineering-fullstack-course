"""Модуль 5 (Делай как в Google, гл. 23-24): Feature Flags и канареечный раскат по хешу user_id."""
import hashlib

class FeatureFlagManager:
    def __init__(self, flags: dict[str, int]):
        # flags: {flag_name: rollout_percentage (0..100)}
        self._flags = flags

    def is_enabled(self, flag_name: str, user_id: str) -> bool:
        pct = self._flags.get(flag_name, 0)
        if pct <= 0:
            return False
        if pct >= 100:
            return True
        bucket = int(hashlib.sha256(f"{flag_name}:{user_id}".encode()).hexdigest(), 16) % 100
        return bucket < pct

if __name__ == "__main__":
    ff = FeatureFlagManager({"new_checkout_ui": 25, "dark_mode": 100, "experimental_ai": 0})
    enabled_users = [f"user_{i}" for i in range(100) if ff.is_enabled("new_checkout_ui", f"user_{i}")]
    print(f"Canary rollout 'new_checkout_ui' (target 25%): enabled for {len(enabled_users)}/100 users")

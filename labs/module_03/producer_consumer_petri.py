"""Модуль 3 (Сети Петри, гл. 5.4): Верификация задачи 'Производитель - Потребитель' (буфер = 3)."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent))
from petri_reachability import PetriNet

if __name__ == "__main__":
    # Позиции:
    # Prod_ready (1), Prod_item_ready (0), Free_slots (3), Buffer_items (0), Cons_ready (1), Cons_has_item (0)
    places = ["Prod_ready", "Prod_item_ready", "Free_slots", "Buffer_items", "Cons_ready", "Cons_has_item"]
    transitions = {
        "produce":     ({"Prod_ready": 1}, {"Prod_item_ready": 1}),
        "put_buffer":  ({"Prod_item_ready": 1, "Free_slots": 1}, {"Prod_ready": 1, "Buffer_items": 1}),
        "get_buffer":  ({"Cons_ready": 1, "Buffer_items": 1}, {"Cons_has_item": 1, "Free_slots": 1}),
        "consume":     ({"Cons_has_item": 1}, {"Cons_ready": 1}),
    }

    pc_net = PetriNet(places, transitions)
    initial = (1, 0, 3, 0, 1, 0)
    report = pc_net.analyze_reachability(initial)

    print("=== Верификация модели 'Производитель - Потребитель' (ёмкость буфера = 3) ===")
    print("Достижимых маркировок:", report["reachable_states"])
    print("Deadlocks обнаружено:", len(report["deadlocks"]))
    print("Максимум фишек в позициях (проверка ограниченности):", report["max_tokens_per_place"])
    assert len(report["deadlocks"]) == 0, "Найдена тупиковая ситуация!"
    assert report["max_tokens_per_place"]["Buffer_items"] == 3, "Нарушена ёмкость буфера!"
    print("[OK] Сеть Петри жива (live) и структурно ограничена (bounded).")

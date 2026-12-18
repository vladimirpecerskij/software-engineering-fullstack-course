"""Модуль 3 (Сети Петри, гл. 2.3-2.5): Построение графа достижимых маркировок и поиск deadlocks."""
from collections import deque

class PetriNet:
    def __init__(self, places: list[str], transitions: dict[str, tuple[dict[str, int], dict[str, int]]]):
        self.places = places
        # transitions: {name: ({in_place: weight}, {out_place: weight})}
        self.transitions = transitions

    def is_enabled(self, marking: tuple[int, ...], t_name: str) -> bool:
        in_arcs, _ = self.transitions[t_name]
        m_dict = dict(zip(self.places, marking))
        return all(m_dict[p] >= w for p, w in in_arcs.items())

    def fire(self, marking: tuple[int, ...], t_name: str) -> tuple[int, ...]:
        in_arcs, out_arcs = self.transitions[t_name]
        m_dict = dict(zip(self.places, marking))
        for p, w in in_arcs.items():
            m_dict[p] -= w
        for p, w in out_arcs.items():
            m_dict[p] += w
        return tuple(m_dict[p] for p in self.places)

    def analyze_reachability(self, initial_marking: tuple[int, ...]) -> dict:
        visited = {initial_marking}
        queue = deque([initial_marking])
        deadlocks = []
        edges = 0

        while queue:
            cur = queue.popleft()
            enabled = [t for t in self.transitions if self.is_enabled(cur, t)]
            if not enabled:
                deadlocks.append(dict(zip(self.places, cur)))
            for t in enabled:
                nxt = self.fire(cur, t)
                edges += 1
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append(nxt)

        return {
            "reachable_states": len(visited),
            "transitions_fired": edges,
            "deadlocks": deadlocks,
            "max_tokens_per_place": {
                p: max(m[i] for m in visited) for i, p in enumerate(self.places)
            },
        }

if __name__ == "__main__":
    # Пример из гл. 5.2 (Задача об обедающих философах с дедлоком: оба берут левую вилку)
    places = ["P1_think", "P1_has_left", "P2_think", "P2_has_left", "Fork1", "Fork2"]
    transitions = {
        "P1_take_left":  ({"P1_think": 1, "Fork1": 1}, {"P1_has_left": 1}),
        "P1_eat_release":({"P1_has_left": 1, "Fork2": 1}, {"P1_think": 1, "Fork1": 1, "Fork2": 1}),
        "P2_take_left":  ({"P2_think": 1, "Fork2": 1}, {"P2_has_left": 1}),
        "P2_eat_release":({"P2_has_left": 1, "Fork1": 1}, {"P2_think": 1, "Fork1": 1, "Fork2": 1}),
    }
    net = PetriNet(places, transitions)
    report = net.analyze_reachability((1, 0, 1, 0, 1, 1))
    print("=== Анализ модели с потенциальным Deadlock (2 философа) ===")
    print("Всего достижимых состояний:", report["reachable_states"])
    print("Найденные тупики (Deadlocks):", report["deadlocks"])

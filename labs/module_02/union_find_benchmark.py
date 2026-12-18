"""Модуль 2 (Ахо, Хопкрофт, Ульман, гл. 4.6): Сравнение наивного Union-Find и DSU со сжатием путей."""
import random
import time

class NaiveUnionFind:
    """Наивная реализация: find O(1), но union O(N) -> общая сложность O(N^2)."""
    def __init__(self, n: int):
        self.comp = list(range(n))

    def find(self, x: int) -> int:
        return self.comp[x]

    def union(self, x: int, y: int) -> bool:
        cx, cy = self.comp[x], self.comp[y]
        if cx == cy:
            return False
        for i in range(len(self.comp)):
            if self.comp[i] == cy:
                self.comp[i] = cx
        return True

class OptimizedUnionFind:
    """Оптимизированный DSU: Path Compression + Union by Rank -> O(alpha(N))."""
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Сжатие путей
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        # Взвешивание по рангу
        if self.rank[rx] < self.rank[ry]:
            self.parent[rx] = ry
        elif self.rank[rx] > self.rank[ry]:
            self.parent[ry] = rx
        else:
            self.parent[ry] = rx
            self.rank[rx] += 1
        return True

if __name__ == "__main__":
    N = 20_000
    EDGES = 100_000
    random.seed(42)
    edges = [(random.randint(0, N - 1), random.randint(0, N - 1)) for _ in range(EDGES)]

    t0 = time.perf_counter()
    naive = NaiveUnionFind(N)
    c1 = sum(1 for u, v in edges if naive.union(u, v))
    t_naive = time.perf_counter() - t0

    t0 = time.perf_counter()
    opt = OptimizedUnionFind(N)
    c2 = sum(1 for u, v in edges if opt.union(u, v))
    t_opt = time.perf_counter() - t0

    assert c1 == c2
    print(f"Nodes: {N}, Edges: {EDGES}, Merged components: {c2}")
    print(f"Naive Union-Find O(N^2):       {t_naive:.4f} sec")
    print(f"Optimized DSU O(alpha(N)):     {t_opt:.4f} sec (speedup: {t_naive / t_opt:.1f}x)")

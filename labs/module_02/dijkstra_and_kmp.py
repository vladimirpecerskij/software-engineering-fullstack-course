"""Модуль 2 (Ахо, Хопкрофт, Ульман, гл. 5.10 и 9.3): Алгоритм Дейкстры и поиск подстроки КМП."""
import heapq

def dijkstra(graph: dict[str, list[tuple[str, int]]], start: str) -> dict[str, float]:
    """Поиск кратчайших путей из start за O((V + E) log V)."""
    dist = {node: float("inf") for node in graph}
    dist[start] = 0
    pq = [(0, start)]

    while pq:
        cur_d, u = heapq.heappop(pq)
        if cur_d > dist[u]:
            continue
        for v, weight in graph[u]:
            if cur_d + weight < dist[v]:
                dist[v] = cur_d + weight
                heapq.heappush(pq, (dist[v], v))
    return dist

def kmp_search(text: str, pattern: str) -> list[int]:
    """Линейный поиск всех вхождений pattern в text за O(N + M) через префикс-функцию."""
    if not pattern:
        return []
    lps = [0] * len(pattern)
    j = 0
    for i in range(1, len(pattern)):
        while j > 0 and pattern[i] != pattern[j]:
            j = lps[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
            lps[i] = j

    matches = []
    j = 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - len(pattern) + 1)
            j = lps[j - 1]
    return matches

if __name__ == "__main__":
    net_graph = {
        "R1": [("R2", 10), ("R3", 5)],
        "R2": [("R3", 2), ("R4", 1)],
        "R3": [("R2", 3), ("R4", 9), ("R5", 2)],
        "R4": [("R5", 4)],
        "R5": [("R1", 7), ("R4", 6)],
    }
    print("Shortest path costs from R1:", dijkstra(net_graph, "R1"))

    log_stream = "ERR_LINK_DOWN_OK_ERR_LINK_DOWN_END"
    print("KMP pattern 'ERR_LINK_DOWN' indices:", kmp_search(log_stream, "ERR_LINK_DOWN"))

"""
#184  Network Delay Time (Dijkstra)   [Medium | Should]
Category : Graphs  ->  Shortest Path / MST
Link     : https://leetcode.com/problems/network-delay-time/
Problem  : Signal travel times on a directed graph. Return how long until ALL nodes receive a signal sent from k (or -1).

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/184_network_delay_time_dijkstra.py
"""

# ---------------- Approach 1: Brute Force (Bellman-Ford: relax every edge, n-1 times) ----------------
# Idea: keep the best known distance to every node. Repeat n-1 times: for every edge
#       (u -> v, w), if dist[u] + w is shorter than dist[v], update dist[v].
# Time: O(V * E)   Space: O(V)
def network_delay_time_brute(times, n, k):
    dist = [float("inf")] * (n + 1)
    dist[k] = 0
    for _ in range(n - 1):
        for u, v, w in times:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    longest = max(dist[1:])
    return -1 if longest == float("inf") else longest


# ---------------- Approach 2: Optimal (Dijkstra with a min-heap) ----------------
# Idea: always expand the closest not-yet-finished node (smallest distance first).
#       A min-heap gives that node quickly. Works because all weights are non-negative.
# Time: O(E log V)   Space: O(V + E)
import heapq


def network_delay_time_optimal(times, n, k):
    graph = {i: [] for i in range(1, n + 1)}
    for u, v, w in times:
        graph[u].append((v, w))
    dist = {}
    heap = [(0, k)]                         # (distance so far, node)
    while heap:
        d, node = heapq.heappop(heap)
        if node in dist:                    # already finalised with a shorter distance
            continue
        dist[node] = d
        for neighbour, weight in graph[node]:
            if neighbour not in dist:
                heapq.heappush(heap, (d + weight, neighbour))
    return max(dist.values()) if len(dist) == n else -1


# ---------------- Test ----------------
if __name__ == "__main__":
    tests = [([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2), ([[1, 2, 1]], 2, 2)]    # expected 2, -1
    for times, n, k in tests:
        print("Brute  :", network_delay_time_brute(times, n, k))
        print("Optimal:", network_delay_time_optimal(times, n, k))

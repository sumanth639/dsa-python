"""
#181  Redundant Connection   [Medium | Should]
Category : Graphs  ->  Union Find (DSU)
Link     : https://leetcode.com/problems/redundant-connection/
Problem  : A tree with n nodes had ONE extra edge added. Return the edge that can be removed so it becomes a tree again (the last such edge in the input).

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/181_redundant_connection.py
"""

# ---------------- Approach 1: Brute Force (remove each edge, check "is it a tree?") ----------------
# Idea: try removing edges starting from the LAST one. If the remaining edges connect all
#       nodes (n-1 edges that form one connected piece), that edge was the redundant one.
# Time: O(E * (V + E))   Space: O(V + E)
def find_redundant_connection_brute(edges):
    n = len(edges)                          # nodes are labelled 1..n

    def connected_without(skip):
        graph = {i: [] for i in range(1, n + 1)}
        for i, (a, b) in enumerate(edges):
            if i != skip:
                graph[a].append(b)
                graph[b].append(a)
        seen = {1}
        stack = [1]
        while stack:
            node = stack.pop()
            for neighbour in graph[node]:
                if neighbour not in seen:
                    seen.add(neighbour)
                    stack.append(neighbour)
        return len(seen) == n               # all nodes reachable -> still connected

    for i in range(len(edges) - 1, -1, -1):
        if connected_without(i):
            return edges[i]
    return []


# ---------------- Approach 2: Optimal (Union-Find) ----------------
# Idea: add edges one at a time, joining groups. The first edge whose two ends are
#       ALREADY in the same group would create a cycle - that is the redundant edge.
# Time: O(E * alpha(V))   Space: O(V)
def find_redundant_connection_optimal(edges):
    parent = list(range(len(edges) + 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in edges:
        root_a, root_b = find(a), find(b)
        if root_a == root_b:                # already connected -> this edge closes a cycle
            return [a, b]
        parent[root_a] = root_b
    return []


# ---------------- Test ----------------
if __name__ == "__main__":
    for edges in ([[1, 2], [1, 3], [2, 3]], [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]):   # expected [2,3], [1,4]
        print("Brute  :", find_redundant_connection_brute(edges))
        print("Optimal:", find_redundant_connection_optimal(edges))

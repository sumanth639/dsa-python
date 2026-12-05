"""
#174  Find if Path Exists in Graph   [Easy | Must]
Category : Graphs  ->  Graph Traversal / Cycle / Topo Sort
Link     : https://leetcode.com/problems/find-if-path-exists-in-graph/
Problem  : Is there a valid path from source to destination in an undirected graph given as an edge list?

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/174_find_if_path_exists_in_graph.py
"""

# ---------------- Approach 1: Brute Force (DFS on an adjacency list) ----------------
# Idea: turn the edge list into an adjacency list, then DFS from the source and see if we
#       ever stand on the destination.
# Time: O(V + E)   Space: O(V + E)
def valid_path_brute(n, edges, source, destination):
    graph = {i: [] for i in range(n)}
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)

    visited = set()

    def dfs(node):
        if node == destination:
            return True
        visited.add(node)
        for neighbour in graph[node]:
            if neighbour not in visited and dfs(neighbour):
                return True
        return False

    return dfs(source)


# ---------------- Approach 2: Optimal (Union-Find / Disjoint Set) ----------------
# Idea: merge the two ends of every edge into one "group". Source and destination are
#       connected exactly when they end up in the same group. No graph needs to be stored.
# Time: O(E * alpha(V)) ~ O(E)   Space: O(V)
def valid_path_optimal(n, edges, source, destination):
    parent = list(range(n))                 # every node starts as its own group leader

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]   # path compression: shortcut towards the leader
            x = parent[x]
        return x

    for a, b in edges:
        parent[find(a)] = find(b)           # union: join the two groups
    return find(source) == find(destination)


# ---------------- Test ----------------
if __name__ == "__main__":
    tests = [(3, [[0, 1], [1, 2], [2, 0]], 0, 2),
             (6, [[0, 1], [0, 2], [3, 5], [5, 4], [4, 3]], 0, 5)]       # expected True, False
    for n, edges, s, d in tests:
        print("Brute  :", valid_path_brute(n, edges, s, d))
        print("Optimal:", valid_path_optimal(n, edges, s, d))

"""
#179  Is Graph Bipartite?   [Medium | Should]
Category : Graphs  ->  Graph Traversal / Cycle / Topo Sort
Link     : https://leetcode.com/problems/is-graph-bipartite/
Problem  : Can the graph's nodes be split into two groups so every edge connects the two groups (bipartite)?

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/179_is_graph_bipartite.py
"""

# ---------------- Approach 1: Brute Force (try every 2-colouring) ----------------
# Idea: there are 2^n ways to colour n nodes with two colours. Check each colouring:
#       valid if no edge joins two nodes of the same colour.
# Time: O(2^n * E)   Space: O(n)
def is_bipartite_brute(graph):
    n = len(graph)
    for mask in range(1 << n):              # bit i of mask = colour of node i
        valid = True
        for node in range(n):
            for neighbour in graph[node]:
                if ((mask >> node) & 1) == ((mask >> neighbour) & 1):
                    valid = False
                    break
            if not valid:
                break
        if valid:
            return True
    return False


# ---------------- Approach 2: Optimal (BFS colouring) ----------------
# Idea: colour a start node 0, all its neighbours 1, their neighbours 0, and so on.
#       If a neighbour already has the SAME colour as the current node -> not bipartite.
#       Start BFS from every uncoloured node (graph may be disconnected).
# Time: O(V + E)   Space: O(V)
def is_bipartite_optimal(graph):
    n = len(graph)
    color = [-1] * n                        # -1 = not coloured yet
    for start in range(n):
        if color[start] != -1:
            continue
        color[start] = 0
        queue = [start]
        while queue:
            node = queue.pop(0)
            for neighbour in graph[node]:
                if color[neighbour] == -1:
                    color[neighbour] = 1 - color[node]      # opposite colour
                    queue.append(neighbour)
                elif color[neighbour] == color[node]:       # clash
                    return False
    return True


# ---------------- Test ----------------
if __name__ == "__main__":
    for graph in ([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]], [[1, 3], [0, 2], [1, 3], [0, 2]]):   # expected False, True
        print("Brute  :", is_bipartite_brute(graph))
        print("Optimal:", is_bipartite_optimal(graph))

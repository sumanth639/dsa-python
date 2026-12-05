"""
#187  Min Cost to Connect All Points (MST)   [Medium | Should]
Category : Graphs  ->  Shortest Path / MST
Link     : https://leetcode.com/problems/min-cost-to-connect-all-points/
Problem  : Connect all 2D points with the minimum total Manhattan-distance cost (Minimum Spanning Tree).

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/187_min_cost_to_connect_all_points_mst.py
"""

# ---------------- Approach 1: Brute Force (Kruskal: sort ALL edges, union-find) ----------------
# Idea: list every possible edge between two points, sort by cost, and take the cheapest
#       edges that do not form a cycle (checked with union-find) until all points are linked.
# Time: O(n^2 log n)   Space: O(n^2)
def min_cost_connect_points_brute(points):
    n = len(points)
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            cost = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
            edges.append((cost, i, j))
    edges.sort()

    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    used = 0
    for cost, i, j in edges:
        root_i, root_j = find(i), find(j)
        if root_i != root_j:                # joins two separate groups -> keep this edge
            parent[root_i] = root_j
            total += cost
            used += 1
            if used == n - 1:
                break
    return total


# ---------------- Approach 2: Optimal (Prim's algorithm, array version) ----------------
# Idea: grow ONE tree from point 0. Keep for every outside point the cheapest cost to
#       connect it to the tree. Repeatedly add the cheapest outside point and update the others.
#       No edge list needed.
# Time: O(n^2)   Space: O(n)
def min_cost_connect_points_optimal(points):
    n = len(points)
    in_tree = [False] * n
    cheapest = [float("inf")] * n           # cheapest known cost to reach each point
    cheapest[0] = 0
    total = 0
    for _ in range(n):
        # pick the cheapest point that is not in the tree yet
        current = -1
        for i in range(n):
            if not in_tree[i] and (current == -1 or cheapest[i] < cheapest[current]):
                current = i
        in_tree[current] = True
        total += cheapest[current]
        for i in range(n):                  # update costs using the new point
            if not in_tree[i]:
                cost = abs(points[current][0] - points[i][0]) + abs(points[current][1] - points[i][1])
                cheapest[i] = min(cheapest[i], cost)
    return total


# ---------------- Test ----------------
if __name__ == "__main__":
    for points in ([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]], [[3, 12], [-2, 5], [-4, 1]]):   # expected 20, 18
        print("Brute  :", min_cost_connect_points_brute(points))
        print("Optimal:", min_cost_connect_points_optimal(points))

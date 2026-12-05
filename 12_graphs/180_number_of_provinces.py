"""
#180  Number of Provinces   [Medium | Should]
Category : Graphs  ->  Union Find (DSU)
Link     : https://leetcode.com/problems/number-of-provinces/
Problem  : Given an n x n matrix where isConnected[i][j] = 1 means cities i and j are directly connected, count the provinces (groups).

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/180_number_of_provinces.py
"""

# ---------------- Approach 1: Brute Force (DFS with a visited set) ----------------
# Idea: for every city not yet visited, start a DFS that visits every city connected to it
#       (directly or indirectly). Each DFS start = one new province.
# Time: O(n^2)   Space: O(n)
def find_circle_num_brute(is_connected):
    n = len(is_connected)
    visited = set()

    def dfs(city):
        visited.add(city)
        for other in range(n):
            if is_connected[city][other] == 1 and other not in visited:
                dfs(other)

    provinces = 0
    for city in range(n):
        if city not in visited:
            provinces += 1
            dfs(city)
    return provinces


# ---------------- Approach 2: Optimal (Union-Find) ----------------
# Idea: start with n separate groups. For every connected pair, merge their groups
#       (only counting a merge when the two were different). Provinces = groups left.
# Time: O(n^2 * alpha(n))   Space: O(n)
def find_circle_num_optimal(is_connected):
    n = len(is_connected)
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]   # path compression
            x = parent[x]
        return x

    groups = n
    for i in range(n):
        for j in range(i + 1, n):
            if is_connected[i][j] == 1:
                root_i, root_j = find(i), find(j)
                if root_i != root_j:        # two different groups -> merge them
                    parent[root_i] = root_j
                    groups -= 1
    return groups


# ---------------- Test ----------------
if __name__ == "__main__":
    for matrix in ([[1, 1, 0], [1, 1, 0], [0, 0, 1]], [[1, 0, 0], [0, 1, 0], [0, 0, 1]]):   # expected 2, 3
        print("Brute  :", find_circle_num_brute(matrix))
        print("Optimal:", find_circle_num_optimal(matrix))

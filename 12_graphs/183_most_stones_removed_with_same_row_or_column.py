"""
#183  Most Stones Removed with Same Row or Column   [Medium | Should]
Category : Graphs  ->  Union Find (DSU)
Link     : https://leetcode.com/problems/most-stones-removed-with-same-row-or-column/
Problem  : Stones sit at grid points. A stone can be removed if another stone shares its row or column. Max stones removable?

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/183_most_stones_removed_with_same_row_or_column.py
"""

# ---------------- Approach 1: Brute Force (graph of stones + DFS components) ----------------
# Idea: connect two stones if they share a row or a column. In every connected group we can
#       remove all stones but one. Answer = total stones - number of groups.
# Time: O(n^2)   Space: O(n)
def remove_stones_brute(stones):
    n = len(stones)
    visited = [False] * n

    def dfs(i):
        visited[i] = True
        for j in range(n):
            if not visited[j] and (stones[i][0] == stones[j][0] or stones[i][1] == stones[j][1]):
                dfs(j)

    groups = 0
    for i in range(n):
        if not visited[i]:
            groups += 1
            dfs(i)
    return n - groups


# ---------------- Approach 2: Optimal (Union-Find on rows and columns) ----------------
# Idea: treat every ROW and every COLUMN as a node. A stone at (r, c) unions node r with
#       node c. Number of groups = distinct leaders among used rows/columns.
#       (Columns get an offset so they never clash with row numbers.)
# Time: O(n * alpha(n))   Space: O(n)
def remove_stones_optimal(stones):
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for r, c in stones:
        parent[find(r)] = find(c + 10001)   # column ids shifted by 10001 (rows/cols are < 10^4)
    groups = len({find(x) for x in list(parent)})
    return len(stones) - groups


# ---------------- Test ----------------
if __name__ == "__main__":
    tests = [[[0, 0], [0, 1], [1, 0], [1, 2], [2, 1], [2, 2]],
             [[0, 0], [0, 2], [1, 1], [2, 0], [2, 2]],
             [[0, 0]]]                      # expected 5, 3, 0
    for stones in tests:
        print("Brute  :", remove_stones_brute(stones))
        print("Optimal:", remove_stones_optimal(stones))

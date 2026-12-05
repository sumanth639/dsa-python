"""
#200  Unique Paths   [Medium | Must]
Category : Dynamic Programming  ->  Grid / 2D DP
Link     : https://leetcode.com/problems/unique-paths/
Problem  : A robot moves only right or down on an m x n grid from the top-left to the bottom-right. Count the paths.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/200_unique_paths.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: paths(r, c) = paths from the cell below + paths from the cell on the right.
# Time: O(2^(m+n))   Space: O(m+n)
def unique_paths_brute(m, n):
    def paths(r, c):
        if r == m - 1 or c == n - 1:        # on the last row or column there is only one way
            return 1
        return paths(r + 1, c) + paths(r, c + 1)

    return paths(0, 0)


# ---------------- Approach 2: Optimal (1D DP, one row at a time) ----------------
# Idea: ways to reach a cell = ways from above + ways from the left.
#       Keep one row; each cell becomes  row[c] = row[c] (above) + row[c-1] (left).
# Time: O(m*n)   Space: O(n)
def unique_paths_optimal(m, n):
    row = [1] * n                           # first row: exactly one way to each cell
    for _ in range(1, m):
        for c in range(1, n):
            row[c] += row[c - 1]
    return row[n - 1]


# ---------------- Test ----------------
if __name__ == "__main__":
    for m, n in ((3, 7), (3, 2), (1, 1)):   # expected 28, 3, 1
        print("Brute  :", unique_paths_brute(m, n))
        print("Optimal:", unique_paths_optimal(m, n))

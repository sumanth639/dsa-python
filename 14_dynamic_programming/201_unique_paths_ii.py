"""
#201  Unique Paths II   [Medium | Should]
Category : Dynamic Programming  ->  Grid / 2D DP
Link     : https://leetcode.com/problems/unique-paths-ii/
Problem  : Same as Unique Paths, but some cells are obstacles (1) that cannot be stepped on.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/201_unique_paths_ii.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: paths(r, c) = paths(down) + paths(right); an obstacle (or leaving the grid) = 0 paths.
# Time: O(2^(m+n))   Space: O(m+n)
def unique_paths_with_obstacles_brute(grid):
    rows, cols = len(grid), len(grid[0])

    def paths(r, c):
        if r >= rows or c >= cols or grid[r][c] == 1:
            return 0
        if r == rows - 1 and c == cols - 1:
            return 1
        return paths(r + 1, c) + paths(r, c + 1)

    return paths(0, 0)


# ---------------- Approach 2: Optimal (1D DP) ----------------
# Idea: same as Unique Paths, but an obstacle cell always gets 0 ways.
# Time: O(m*n)   Space: O(n)
def unique_paths_with_obstacles_optimal(grid):
    rows, cols = len(grid), len(grid[0])
    row = [0] * cols
    row[0] = 1 if grid[0][0] == 0 else 0    # starting cell
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                row[c] = 0                  # obstacle: no way to be here
            elif c > 0:
                row[c] += row[c - 1]        # above (already in row[c]) + left
    return row[cols - 1]


# ---------------- Test ----------------
if __name__ == "__main__":
    for grid in ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], [[0, 1], [0, 0]]):      # expected 2, 1
        print("Brute  :", unique_paths_with_obstacles_brute(grid))
        print("Optimal:", unique_paths_with_obstacles_optimal(grid))

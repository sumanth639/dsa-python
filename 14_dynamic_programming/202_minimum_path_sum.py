"""
#202  Minimum Path Sum   [Medium | Should]
Category : Dynamic Programming  ->  Grid / 2D DP
Link     : https://leetcode.com/problems/minimum-path-sum/
Problem  : Find the path (moving only right/down) from top-left to bottom-right with the smallest sum of cell values.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/202_minimum_path_sum.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: cost(r, c) = grid[r][c] + the cheaper of continuing down or right.
# Time: O(2^(m+n))   Space: O(m+n)
def min_path_sum_brute(grid):
    rows, cols = len(grid), len(grid[0])

    def cost(r, c):
        if r == rows - 1 and c == cols - 1:
            return grid[r][c]
        best = float("inf")
        if r + 1 < rows:
            best = min(best, cost(r + 1, c))
        if c + 1 < cols:
            best = min(best, cost(r, c + 1))
        return grid[r][c] + best

    return cost(0, 0)


# ---------------- Approach 2: Optimal (1D DP) ----------------
# Idea: cheapest cost to reach a cell = its value + min(cost from above, cost from left).
#       Keep a single row of costs and update it row by row.
# Time: O(m*n)   Space: O(n)
def min_path_sum_optimal(grid):
    rows, cols = len(grid), len(grid[0])
    row = [float("inf")] * cols
    row[0] = 0
    for r in range(rows):
        for c in range(cols):
            from_left = row[c - 1] if c > 0 else float("inf")
            row[c] = grid[r][c] + min(row[c], from_left)    # row[c] still holds "from above"
    return row[cols - 1]


# ---------------- Test ----------------
if __name__ == "__main__":
    for grid in ([[1, 3, 1], [1, 5, 1], [4, 2, 1]], [[1, 2, 3], [4, 5, 6]]):    # expected 7, 12
        print("Brute  :", min_path_sum_brute(grid))
        print("Optimal:", min_path_sum_optimal(grid))

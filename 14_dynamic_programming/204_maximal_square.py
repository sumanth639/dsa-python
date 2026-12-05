"""
#204  Maximal Square   [Medium | Should]
Category : Dynamic Programming  ->  Grid / 2D DP
Link     : https://leetcode.com/problems/maximal-square/
Problem  : Find the largest square containing only '1's in a binary matrix and return its AREA.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/204_maximal_square.py
"""

# ---------------- Approach 1: Brute Force (grow a square from every cell) ----------------
# Idea: from every cell that is '1', try to grow a square size by size; check each new
#       row/column added still contains only '1's.
# Time: O((m*n) * min(m,n)^2)   Space: O(1)
def maximal_square_brute(matrix):
    rows, cols = len(matrix), len(matrix[0])
    best = 0
    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] != "1":
                continue
            size = 1
            while r + size < rows and c + size < cols:
                # check the new bottom row and new right column of the bigger square
                ok = all(matrix[r + size][c + k] == "1" for k in range(size + 1)) and \
                     all(matrix[r + k][c + size] == "1" for k in range(size + 1))
                if not ok:
                    break
                size += 1
            best = max(best, size)
    return best * best


# ---------------- Approach 2: Optimal (DP: side of the biggest square ending at each cell) ----------------
# Idea: dp[r][c] = side length of the largest square whose BOTTOM-RIGHT corner is (r, c).
#       If the cell is '1': dp = 1 + min(dp above, dp left, dp diagonal).
# Time: O(m*n)   Space: O(n)
def maximal_square_optimal(matrix):
    rows, cols = len(matrix), len(matrix[0])
    previous = [0] * (cols + 1)             # dp of the row above (with a 0 border on the left)
    best = 0
    for r in range(rows):
        current = [0] * (cols + 1)
        for c in range(1, cols + 1):
            if matrix[r][c - 1] == "1":
                current[c] = 1 + min(previous[c], current[c - 1], previous[c - 1])
                best = max(best, current[c])
        previous = current
    return best * best


# ---------------- Test ----------------
if __name__ == "__main__":
    matrix = [list("10100"), list("10111"), list("11111"), list("10010")]   # expected 4
    print("Brute  :", maximal_square_brute(matrix))
    print("Optimal:", maximal_square_optimal(matrix))

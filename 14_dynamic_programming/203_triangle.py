"""
#203  Triangle   [Medium | Should]
Category : Dynamic Programming  ->  Grid / 2D DP
Link     : https://leetcode.com/problems/triangle/
Problem  : Find the minimum path sum from the top of a triangle to the bottom (move to adjacent numbers on the row below).

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/203_triangle.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: from (row, i) you may go to (row+1, i) or (row+1, i+1). Try both, add the cheaper.
# Time: O(2^n)   Space: O(n)
def minimum_total_brute(triangle):
    def cost(row, i):
        if row == len(triangle) - 1:
            return triangle[row][i]
        return triangle[row][i] + min(cost(row + 1, i), cost(row + 1, i + 1))

    return cost(0, 0)


# ---------------- Approach 2: Optimal (bottom-up DP in O(n) space) ----------------
# Idea: start from the last row. For each higher row, every number becomes
#       itself + the smaller of the two numbers below it. The top number is the answer.
# Time: O(n^2)   Space: O(n)
def minimum_total_optimal(triangle):
    dp = triangle[-1][:]                    # costs for the last row
    for row in range(len(triangle) - 2, -1, -1):
        for i in range(len(triangle[row])):
            dp[i] = triangle[row][i] + min(dp[i], dp[i + 1])
    return dp[0]


# ---------------- Test ----------------
if __name__ == "__main__":
    for triangle in ([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]], [[-10]]):      # expected 11, -10
        print("Brute  :", minimum_total_brute(triangle))
        print("Optimal:", minimum_total_optimal(triangle))

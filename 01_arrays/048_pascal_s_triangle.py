"""
#48  Pascal's Triangle   [Easy | Must]
Category : Arrays  ->  Matrix / In-place
Link     : https://leetcode.com/problems/pascals-triangle/
Problem  : Return the first numRows rows of Pascal's triangle.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/048_pascal_s_triangle.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: every entry is a combination C(row, col) = row! / (col! * (row-col)!).
#       Compute each one with factorials.
# Time: O(n^2 * n) because of factorials   Space: O(n^2) output
def generate_brute(num_rows):
    def factorial(x):
        result = 1
        for i in range(2, x + 1):
            result *= i
        return result

    triangle = []
    for row in range(num_rows):
        current = []
        for col in range(row + 1):
            current.append(factorial(row) // (factorial(col) * factorial(row - col)))
        triangle.append(current)
    return triangle


# ---------------- Approach 2: Optimal (build from previous row) ----------------
# Idea: each inner number = the two numbers above it added together.
#       Edges are always 1.
# Time: O(n^2)   Space: O(n^2) output
def generate_optimal(num_rows):
    triangle = []
    for row in range(num_rows):
        current = [1] * (row + 1)           # start with all 1s (edges stay 1)
        for col in range(1, row):
            current[col] = triangle[row - 1][col - 1] + triangle[row - 1][col]
        triangle.append(current)
    return triangle


# ---------------- Test ----------------
if __name__ == "__main__":
    # expected [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
    print("Brute  :", generate_brute(5))
    print("Optimal:", generate_optimal(5))

"""
#49  Rotate Image   [Medium | Must]
Category : Arrays  ->  Matrix / In-place
Link     : https://leetcode.com/problems/rotate-image/
Problem  : Rotate an n x n matrix 90 degrees clockwise, in-place.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/049_rotate_image.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: build a NEW matrix. Element at (row, col) moves to (col, n-1-row).
# Time: O(n^2)   Space: O(n^2)
def rotate_brute(matrix):
    n = len(matrix)
    rotated = [[0] * n for _ in range(n)]
    for row in range(n):
        for col in range(n):
            rotated[col][n - 1 - row] = matrix[row][col]
    for row in range(n):                    # copy back so the original is modified
        matrix[row] = rotated[row]
    return matrix


# ---------------- Approach 2: Optimal (Transpose + Reverse each row) ----------------
# Idea: rotating 90 degrees clockwise = flip over the diagonal (transpose),
#       then reverse every row. All done in-place.
# Time: O(n^2)   Space: O(1)
def rotate_optimal(matrix):
    n = len(matrix)
    for row in range(n):                    # transpose: swap (row, col) with (col, row)
        for col in range(row + 1, n):
            matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]
    for row in range(n):                    # reverse each row
        matrix[row].reverse()
    return matrix


# ---------------- Test ----------------
if __name__ == "__main__":
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]      # expected [[7,4,1],[8,5,2],[9,6,3]]
    print("Brute  :", rotate_brute([r[:] for r in matrix]))
    print("Optimal:", rotate_optimal([r[:] for r in matrix]))

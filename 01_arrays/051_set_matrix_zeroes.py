"""
#51  Set Matrix Zeroes   [Medium | Must]
Category : Arrays  ->  Matrix / In-place
Link     : https://leetcode.com/problems/set-matrix-zeroes/
Problem  : If a cell is 0, set its entire row and column to 0 (in-place).

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/051_set_matrix_zeroes.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: make a COPY of the matrix. Look at the copy for zeros, and zero rows/cols in the original.
# Time: O(m*n*(m+n))   Space: O(m*n)
def set_zeroes_brute(matrix):
    rows, cols = len(matrix), len(matrix[0])
    original = [row[:] for row in matrix]   # untouched copy to read from
    for r in range(rows):
        for c in range(cols):
            if original[r][c] == 0:
                for k in range(cols):
                    matrix[r][k] = 0        # zero the row
                for k in range(rows):
                    matrix[k][c] = 0        # zero the column
    return matrix


# ---------------- Approach 2: Optimal (use first row & column as markers) ----------------
# Idea: instead of extra arrays, store "this row/col must be zero" inside the
#       matrix's own first row and first column. Remember separately if the
#       first row / first column themselves had a zero.
# Time: O(m*n)   Space: O(1)
def set_zeroes_optimal(matrix):
    rows, cols = len(matrix), len(matrix[0])
    first_row_zero = any(matrix[0][c] == 0 for c in range(cols))
    first_col_zero = any(matrix[r][0] == 0 for r in range(rows))

    for r in range(1, rows):                # mark: matrix[r][0] and matrix[0][c]
        for c in range(1, cols):
            if matrix[r][c] == 0:
                matrix[r][0] = 0
                matrix[0][c] = 0

    for r in range(1, rows):                # use the markers to zero cells
        for c in range(1, cols):
            if matrix[r][0] == 0 or matrix[0][c] == 0:
                matrix[r][c] = 0

    if first_row_zero:
        for c in range(cols):
            matrix[0][c] = 0
    if first_col_zero:
        for r in range(rows):
            matrix[r][0] = 0
    return matrix


# ---------------- Test ----------------
if __name__ == "__main__":
    matrix = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]     # expected [[0,0,0,0],[0,4,5,0],[0,3,1,0]]
    print("Brute  :", set_zeroes_brute([r[:] for r in matrix]))
    print("Optimal:", set_zeroes_optimal([r[:] for r in matrix]))

"""
#50  Spiral Matrix   [Medium | Must]
Category : Arrays  ->  Matrix / In-place
Link     : https://leetcode.com/problems/spiral-matrix/
Problem  : Return all elements of a matrix in spiral order.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/050_spiral_matrix.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: simulate walking: go right, turn down at the wall, left, up ... Use a
#       'visited' grid to know when to turn.
# Time: O(m*n)   Space: O(m*n) for visited
def spiral_order_brute(matrix):
    rows, cols = len(matrix), len(matrix[0])
    visited = [[False] * cols for _ in range(rows)]
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]     # right, down, left, up
    result = []
    r = c = d = 0
    for _ in range(rows * cols):
        result.append(matrix[r][c])
        visited[r][c] = True
        nr, nc = r + directions[d][0], c + directions[d][1]
        if not (0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]):
            d = (d + 1) % 4                 # blocked -> turn clockwise
            nr, nc = r + directions[d][0], c + directions[d][1]
        r, c = nr, nc
    return result


# ---------------- Approach 2: Optimal (shrinking boundaries) ----------------
# Idea: keep four borders (top, bottom, left, right). Walk the top row, right column,
#       bottom row, left column, shrinking the borders after each side.
# Time: O(m*n)   Space: O(1) extra
def spiral_order_optimal(matrix):
    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        for col in range(left, right + 1):          # top row, left -> right
            result.append(matrix[top][col])
        top += 1
        for row in range(top, bottom + 1):          # right column, top -> bottom
            result.append(matrix[row][right])
        right -= 1
        if top <= bottom:                           # bottom row, right -> left
            for col in range(right, left - 1, -1):
                result.append(matrix[bottom][col])
            bottom -= 1
        if left <= right:                           # left column, bottom -> top
            for row in range(bottom, top - 1, -1):
                result.append(matrix[row][left])
            left += 1
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]  # expected [1,2,3,4,8,12,11,10,9,5,6,7]
    print("Brute  :", spiral_order_brute(matrix))
    print("Optimal:", spiral_order_optimal(matrix))

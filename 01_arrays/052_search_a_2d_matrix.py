"""
#52  Search a 2D Matrix   [Medium | Should]
Category : Arrays  ->  Matrix / In-place
Link     : https://leetcode.com/problems/search-a-2d-matrix/
Problem  : Search target in a matrix whose rows are sorted and each row starts after the previous row ends.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/052_search_a_2d_matrix.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: check every cell.
# Time: O(m*n)   Space: O(1)
def search_matrix_brute(matrix, target):
    for row in matrix:
        for value in row:
            if value == target:
                return True
    return False


# ---------------- Approach 2: Optimal (Binary Search on the flattened matrix) ----------------
# Idea: the matrix behaves like ONE sorted list of m*n numbers. Binary search over
#       positions 0..m*n-1; position p is at row p // cols, column p % cols.
# Time: O(log(m*n))   Space: O(1)
def search_matrix_optimal(matrix, target):
    rows, cols = len(matrix), len(matrix[0])
    low, high = 0, rows * cols - 1
    while low <= high:
        mid = (low + high) // 2
        value = matrix[mid // cols][mid % cols]     # convert 1D position -> (row, col)
        if value == target:
            return True
        elif value < target:
            low = mid + 1
        else:
            high = mid - 1
    return False


# ---------------- Test ----------------
if __name__ == "__main__":
    matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    for target in (3, 13):                  # expected True, False
        print("Brute  :", search_matrix_brute(matrix, target))
        print("Optimal:", search_matrix_optimal(matrix, target))

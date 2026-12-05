"""
#130  N-Queens   [Hard | Stretch]
Category : Recursion & Backtracking  ->  Grid / Constraint Search
Link     : https://leetcode.com/problems/n-queens/
Problem  : Place n queens on an n x n board so that no two queens attack each other. Return all solutions.

How to run (open a terminal inside the "python" folder):
    python3 08_recursion_and_backtracking/130_n_queens.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: put exactly one queen in every row; try EVERY possible column choice for each
#       row (n^n layouts) and check at the end whether any two queens attack.
# Time: O(n^n * n^2)   Space: O(n)
from itertools import product


def solve_n_queens_brute(n):
    def to_board(cols):
        return ["." * c + "Q" + "." * (n - c - 1) for c in cols]

    result = []
    for cols in product(range(n), repeat=n):            # cols[row] = column of that row's queen
        valid = True
        for r1 in range(n):
            for r2 in range(r1 + 1, n):
                same_column = cols[r1] == cols[r2]
                same_diagonal = abs(cols[r1] - cols[r2]) == r2 - r1
                if same_column or same_diagonal:
                    valid = False
        if valid:
            result.append(to_board(cols))
    return result


# ---------------- Approach 2: Optimal (Backtracking with column & diagonal sets) ----------------
# Idea: place queens row by row. Keep sets of used columns and used diagonals:
#       cells on the same "\" diagonal share (row - col), on the same "/" diagonal share (row + col).
#       A square is safe only if its column and both diagonals are free.
# Time: O(n!)   Space: O(n)
def solve_n_queens_optimal(n):
    result = []
    cols = []                               # cols[row] = column of the queen in that row
    used_cols, diag1, diag2 = set(), set(), set()

    def backtrack(row):
        if row == n:
            result.append(["." * c + "Q" + "." * (n - c - 1) for c in cols])
            return
        for col in range(n):
            if col in used_cols or (row - col) in diag1 or (row + col) in diag2:
                continue                    # square is attacked
            cols.append(col)                # choose
            used_cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            backtrack(row + 1)              # explore
            cols.pop()                      # un-choose
            used_cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    backtrack(0)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    n = 4                                   # expected 2 solutions
    print("Brute  :", sorted(solve_n_queens_brute(n)))
    print("Optimal:", sorted(solve_n_queens_optimal(n)))

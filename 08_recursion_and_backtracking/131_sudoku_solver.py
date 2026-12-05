"""
#131  Sudoku Solver   [Hard | Stretch]
Category : Recursion & Backtracking  ->  Grid / Constraint Search
Link     : https://leetcode.com/problems/sudoku-solver/
Problem  : Solve a 9x9 Sudoku puzzle (fill every '.' so each row, column and 3x3 box contains 1-9 once).

How to run (open a terminal inside the "python" folder):
    python3 08_recursion_and_backtracking/131_sudoku_solver.py
"""

# ---------------- Approach 1: Brute Force (backtracking, re-scan to check validity) ----------------
# Idea: find the first empty cell, try digits 1-9, and for each digit scan the row,
#       column and box to see if it is allowed. Recurse; undo if we get stuck.
# Time: exponential   Space: O(81)
def solve_sudoku_brute(board):
    def is_allowed(r, c, digit):
        for k in range(9):
            if board[r][k] == digit or board[k][c] == digit:
                return False
        box_r, box_c = (r // 3) * 3, (c // 3) * 3
        for i in range(box_r, box_r + 3):
            for j in range(box_c, box_c + 3):
                if board[i][j] == digit:
                    return False
        return True

    def solve():
        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    for digit in "123456789":
                        if is_allowed(r, c, digit):
                            board[r][c] = digit         # choose
                            if solve():                 # explore
                                return True
                            board[r][c] = "."           # un-choose
                    return False                        # no digit fits -> backtrack
        return True                                     # no empty cell left -> solved

    solve()
    return board


# ---------------- Approach 2: Optimal (sets + always fill the most constrained cell) ----------------
# Idea: keep a set of used digits for each row/column/box so "is it allowed?" is O(1).
#       Also choose the empty cell with the FEWEST possible digits first (MRV) - this
#       cuts the search tree dramatically.
# Time: much faster in practice   Space: O(81)
def solve_sudoku_optimal(board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    empties = []
    for r in range(9):
        for c in range(9):
            if board[r][c] == ".":
                empties.append((r, c))
            else:
                rows[r].add(board[r][c])
                cols[c].add(board[r][c])
                boxes[(r // 3) * 3 + c // 3].add(board[r][c])

    def candidates(r, c):
        used = rows[r] | cols[c] | boxes[(r // 3) * 3 + c // 3]
        return [d for d in "123456789" if d not in used]

    def solve():
        if not empties:
            return True
        # pick the empty cell with the fewest candidates
        best_index, best_options = 0, None
        for i, (r, c) in enumerate(empties):
            options = candidates(r, c)
            if best_options is None or len(options) < len(best_options):
                best_index, best_options = i, options
            if len(options) == 0:
                return False                # dead end
        r, c = empties.pop(best_index)
        box = (r // 3) * 3 + c // 3
        for digit in best_options:
            board[r][c] = digit             # choose
            rows[r].add(digit)
            cols[c].add(digit)
            boxes[box].add(digit)
            if solve():                     # explore
                return True
            board[r][c] = "."               # un-choose
            rows[r].remove(digit)
            cols[c].remove(digit)
            boxes[box].remove(digit)
        empties.insert(best_index, (r, c))  # put the cell back before backtracking
        return False

    solve()
    return board


# ---------------- Test ----------------
if __name__ == "__main__":
    puzzle = [
        "53..7....", "6..195...", ".98....6.",
        "8...6...3", "4..8.3..1", "7...2...6",
        ".6....28.", "...419..5", "....8..79",
    ]
    # expected first row 534678912, last row 345286179
    brute = solve_sudoku_brute([list(row) for row in puzzle])
    optimal = solve_sudoku_optimal([list(row) for row in puzzle])
    print("Brute  :", ["".join(row) for row in brute])
    print("Optimal:", ["".join(row) for row in optimal])

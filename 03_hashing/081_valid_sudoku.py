"""
#81  Valid Sudoku   [Medium | Should]
Category : Hashing  ->  Design with HashMap / HashSet
Link     : https://leetcode.com/problems/valid-sudoku/
Problem  : Check whether a 9x9 Sudoku board is valid (no repeated digit in a row, column or 3x3 box).

How to run (open a terminal inside the "python" folder):
    python3 03_hashing/081_valid_sudoku.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every filled cell, scan its row, its column and its 3x3 box looking
#       for another cell with the same digit.
# Time: O(81 * 27) = O(1) for a fixed board   Space: O(1)
def is_valid_sudoku_brute(board):
    for r in range(9):
        for c in range(9):
            value = board[r][c]
            if value == ".":
                continue
            for k in range(9):
                if k != c and board[r][k] == value:     # same row
                    return False
                if k != r and board[k][c] == value:     # same column
                    return False
            box_r, box_c = (r // 3) * 3, (c // 3) * 3   # top-left of the 3x3 box
            for i in range(box_r, box_r + 3):
                for j in range(box_c, box_c + 3):
                    if (i, j) != (r, c) and board[i][j] == value:
                        return False
    return True


# ---------------- Approach 2: Optimal (one pass with 3 sets) ----------------
# Idea: keep a set of seen digits for every row, every column and every box.
#       If a digit is already in its row/col/box set -> invalid.
# Time: O(81)   Space: O(81)
def is_valid_sudoku_optimal(board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    for r in range(9):
        for c in range(9):
            value = board[r][c]
            if value == ".":
                continue
            box = (r // 3) * 3 + (c // 3)   # box number 0..8
            if value in rows[r] or value in cols[c] or value in boxes[box]:
                return False
            rows[r].add(value)
            cols[c].add(value)
            boxes[box].add(value)
    return True


# ---------------- Test ----------------
if __name__ == "__main__":
    board = [
        ["5", "3", ".", ".", "7", ".", ".", ".", "."],
        ["6", ".", ".", "1", "9", "5", ".", ".", "."],
        [".", "9", "8", ".", ".", ".", ".", "6", "."],
        ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
        ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
        [".", "6", ".", ".", ".", ".", "2", "8", "."],
        [".", ".", ".", "4", "1", "9", ".", ".", "5"],
        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
    ]
    print("Brute  :", is_valid_sudoku_brute(board))      # expected True
    print("Optimal:", is_valid_sudoku_optimal(board))
    board[0][0] = "8"                                    # now two 8s in the first column
    print("Brute  :", is_valid_sudoku_brute(board))      # expected False
    print("Optimal:", is_valid_sudoku_optimal(board))

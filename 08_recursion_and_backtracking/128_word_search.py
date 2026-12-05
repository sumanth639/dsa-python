"""
#128  Word Search   [Medium | Must]
Category : Recursion & Backtracking  ->  Grid / Constraint Search
Link     : https://leetcode.com/problems/word-search/
Problem  : Does the word exist in the grid by moving to adjacent cells (up/down/left/right), without reusing a cell?

How to run (open a terminal inside the "python" folder):
    python3 08_recursion_and_backtracking/128_word_search.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: DFS from every cell. Remember the cells of the CURRENT path in a list and
#       check "is this cell already in my path?" by scanning that list.
# Time: O(m*n * 4^L)   Space: O(L)
def exist_brute(board, word):
    rows, cols = len(board), len(board[0])

    def dfs(r, c, index, path):
        if board[r][c] != word[index]:
            return False
        if index == len(word) - 1:          # matched the last letter
            return True
        path.append((r, c))
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in path:
                if dfs(nr, nc, index + 1, path):
                    return True
        path.pop()
        return False

    for r in range(rows):
        for c in range(cols):
            if dfs(r, c, 0, []):
                return True
    return False


# ---------------- Approach 2: Optimal (DFS marking cells in-place + quick letter check) ----------------
# Idea: instead of a path list, temporarily overwrite the current cell with '#' so we
#       cannot step on it again, and restore it when we backtrack. Also quit at once if
#       the board does not even contain enough of each letter.
# Time: O(m*n * 3^L)   Space: O(L) recursion
def exist_optimal(board, word):
    rows, cols = len(board), len(board[0])
    board = [row[:] for row in board]       # do not damage the caller's board

    # quick rejection: the board must have at least as many of each letter as the word
    counts = {}
    for row in board:
        for ch in row:
            counts[ch] = counts.get(ch, 0) + 1
    for ch in word:
        counts[ch] = counts.get(ch, 0) - 1
        if counts[ch] < 0:
            return False

    def dfs(r, c, index):
        if index == len(word):
            return True
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[index]:
            return False
        saved = board[r][c]
        board[r][c] = "#"                   # mark as visited
        found = (dfs(r + 1, c, index + 1) or dfs(r - 1, c, index + 1) or
                 dfs(r, c + 1, index + 1) or dfs(r, c - 1, index + 1))
        board[r][c] = saved                 # un-mark (backtrack)
        return found

    for r in range(rows):
        for c in range(cols):
            if dfs(r, c, 0):
                return True
    return False


# ---------------- Test ----------------
if __name__ == "__main__":
    board = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
    for word in ("ABCCED", "SEE", "ABCB"):  # expected True, True, False
        print("Brute  :", exist_brute(board, word))
        print("Optimal:", exist_optimal(board, word))

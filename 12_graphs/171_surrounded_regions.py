"""
#171  Surrounded Regions   [Medium | Should]
Category : Graphs  ->  BFS / DFS on Grid
Link     : https://leetcode.com/problems/surrounded-regions/
Problem  : Flip every 'O' region that is completely surrounded by 'X' (regions touching the border stay).

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/171_surrounded_regions.py
"""

# ---------------- Approach 1: Brute Force (explore every region, check if it touches the border) ----------------
# Idea: for each unvisited 'O', DFS its whole region while noting whether any cell is on
#       the border. If it never touched the border, flip the whole region to 'X'.
# Time: O(m*n)   Space: O(m*n)
def solve_brute(board):
    rows, cols = len(board), len(board[0])
    visited = [[False] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == "O" and not visited[r][c]:
                region = []
                touches_border = False
                stack = [(r, c)]
                visited[r][c] = True
                while stack:
                    cr, cc = stack.pop()
                    region.append((cr, cc))
                    if cr in (0, rows - 1) or cc in (0, cols - 1):
                        touches_border = True
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = cr + dr, cc + dc
                        if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O" and not visited[nr][nc]:
                            visited[nr][nc] = True
                            stack.append((nr, nc))
                if not touches_border:
                    for cr, cc in region:
                        board[cr][cc] = "X"
    return board


# ---------------- Approach 2: Optimal (mark the SAFE cells from the border first) ----------------
# Idea: any 'O' connected to the border is safe. DFS from every border 'O' and mark those
#       cells '#'. Then flip all remaining 'O' to 'X' and turn '#' back into 'O'.
# Time: O(m*n)   Space: O(m*n) recursion worst case
def solve_optimal(board):
    rows, cols = len(board), len(board[0])

    def mark_safe(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != "O":
            return
        board[r][c] = "#"                   # safe
        mark_safe(r + 1, c)
        mark_safe(r - 1, c)
        mark_safe(r, c + 1)
        mark_safe(r, c - 1)

    for r in range(rows):
        mark_safe(r, 0)
        mark_safe(r, cols - 1)
    for c in range(cols):
        mark_safe(0, c)
        mark_safe(rows - 1, c)

    for r in range(rows):
        for c in range(cols):
            if board[r][c] == "O":
                board[r][c] = "X"           # surrounded -> flip
            elif board[r][c] == "#":
                board[r][c] = "O"           # safe -> restore
    return board


# ---------------- Test ----------------
if __name__ == "__main__":
    board = [list("XXXX"), list("XOOX"), list("XXOX"), list("XOXX")]
    # expected ["XXXX", "XXXX", "XXXX", "XOXX"]
    print("Brute  :", ["".join(r) for r in solve_brute([row[:] for row in board])])
    print("Optimal:", ["".join(r) for r in solve_optimal([row[:] for row in board])])

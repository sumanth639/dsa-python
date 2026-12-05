"""
#170  01 Matrix   [Medium | Should]
Category : Graphs  ->  BFS / DFS on Grid
Link     : https://leetcode.com/problems/01-matrix/
Problem  : For every cell return the distance to the nearest 0 (moving up/down/left/right).

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/170_01_matrix.py
"""

# ---------------- Approach 1: Brute Force (check every 0 for every cell) ----------------
# Idea: for each cell that is 1, scan the whole grid for 0s and keep the smallest
#       distance. With no obstacles the distance is |dr| + |dc|.
# Time: O((m*n)^2)   Space: O(m*n)
def update_matrix_brute(mat):
    rows, cols = len(mat), len(mat[0])
    result = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if mat[r][c] == 0:
                continue
            best = float("inf")
            for r2 in range(rows):
                for c2 in range(cols):
                    if mat[r2][c2] == 0:
                        best = min(best, abs(r - r2) + abs(c - c2))
            result[r][c] = best
    return result


# ---------------- Approach 2: Optimal (multi-source BFS from all zeros) ----------------
# Idea: start BFS from EVERY 0 at once. The first time BFS reaches a cell is its shortest
#       distance to any 0.
# Time: O(m*n)   Space: O(m*n)
def update_matrix_optimal(mat):
    rows, cols = len(mat), len(mat[0])
    dist = [[-1] * cols for _ in range(rows)]
    queue = []
    for r in range(rows):
        for c in range(cols):
            if mat[r][c] == 0:
                dist[r][c] = 0
                queue.append((r, c))
    head = 0
    while head < len(queue):
        r, c = queue[head]
        head += 1
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and dist[nr][nc] == -1:
                dist[nr][nc] = dist[r][c] + 1
                queue.append((nr, nc))
    return dist


# ---------------- Test ----------------
if __name__ == "__main__":
    mat = [[0, 0, 0], [0, 1, 0], [1, 1, 1]]         # expected [[0,0,0],[0,1,0],[1,2,1]]
    print("Brute  :", update_matrix_brute(mat))
    print("Optimal:", update_matrix_optimal(mat))

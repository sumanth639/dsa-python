"""
#169  Rotting Oranges   [Medium | Must]
Category : Graphs  ->  BFS / DFS on Grid
Link     : https://leetcode.com/problems/rotting-oranges/
Problem  : Grid: 0 empty, 1 fresh orange, 2 rotten. Each minute rot spreads to adjacent fresh oranges. Minutes until none fresh (or -1).

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/169_rotting_oranges.py
"""

# ---------------- Approach 1: Brute Force (simulate minute by minute, scan the whole grid) ----------------
# Idea: every minute, look at EVERY cell; fresh oranges next to a rotten one rot (all at once).
#       Stop when nothing changes. If fresh oranges remain, answer -1.
# Time: O((m*n)^2) worst case   Space: O(m*n)
def oranges_rotting_brute(grid):
    rows, cols = len(grid), len(grid[0])
    minutes = 0
    while True:
        to_rot = []
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 2:
                            to_rot.append((r, c))
                            break
        if not to_rot:                      # nothing changed -> stop
            break
        for r, c in to_rot:
            grid[r][c] = 2
        minutes += 1
    for row in grid:
        if 1 in row:
            return -1
    return minutes


# ---------------- Approach 2: Optimal (multi-source BFS) ----------------
# Idea: put ALL rotten oranges in the queue at time 0. BFS level = one minute.
#       Only touch cells that actually change.
# Time: O(m*n)   Space: O(m*n)
def oranges_rotting_optimal(grid):
    rows, cols = len(grid), len(grid[0])
    queue = []
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1
    minutes = 0
    while queue and fresh > 0:
        next_queue = []
        for r, c in queue:                  # everything in 'queue' rots its neighbours this minute
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    next_queue.append((nr, nc))
        queue = next_queue
        minutes += 1
    return minutes if fresh == 0 else -1


# ---------------- Test ----------------
if __name__ == "__main__":
    for grid in ([[2, 1, 1], [1, 1, 0], [0, 1, 1]], [[2, 1, 1], [0, 1, 1], [1, 0, 1]], [[0, 2]]):    # expected 4, -1, 0
        print("Brute  :", oranges_rotting_brute([r[:] for r in grid]))
        print("Optimal:", oranges_rotting_optimal([r[:] for r in grid]))

"""
#167  Number of Islands   [Medium | Must]
Category : Graphs  ->  BFS / DFS on Grid
Link     : https://leetcode.com/problems/number-of-islands/
Problem  : Count the islands in a grid of '1' (land) and '0' (water); islands connect up/down/left/right.

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/167_number_of_islands.py
"""

# ---------------- Approach 1: Brute Force (DFS with a separate visited grid) ----------------
# Idea: scan every cell. When we meet unvisited land, that is a NEW island: count it and
#       use DFS to mark the whole island as visited.
# Time: O(m*n)   Space: O(m*n) for the visited grid
def num_islands_brute(grid):
    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return
        if grid[r][c] == "0" or visited[r][c]:
            return
        visited[r][c] = True
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and not visited[r][c]:
                islands += 1
                dfs(r, c)
    return islands


# ---------------- Approach 2: Optimal (BFS, "sink" visited land in the grid itself) ----------------
# Idea: instead of a visited grid, turn visited land into '0' ("sink the island").
#       That removes the extra memory. BFS avoids deep recursion.
# Time: O(m*n)   Space: O(min(m, n)) queue
def num_islands_optimal(grid):
    rows, cols = len(grid), len(grid[0])
    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                islands += 1
                grid[r][c] = "0"            # sink the starting cell
                queue = [(r, c)]
                while queue:
                    cr, cc = queue.pop(0)
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = cr + dr, cc + dc
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                            grid[nr][nc] = "0"
                            queue.append((nr, nc))
    return islands


# ---------------- Test ----------------
if __name__ == "__main__":
    grid = [list("11000"), list("11000"), list("00100"), list("00011")]     # expected 3
    print("Brute  :", num_islands_brute([row[:] for row in grid]))
    print("Optimal:", num_islands_optimal([row[:] for row in grid]))

"""
#168  Max Area of Island   [Medium | Should]
Category : Graphs  ->  BFS / DFS on Grid
Link     : https://leetcode.com/problems/max-area-of-island/
Problem  : Return the area (number of cells) of the largest island in a binary grid.

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/168_max_area_of_island.py
"""

# ---------------- Approach 1: Brute Force (recursive DFS + visited grid) ----------------
# Idea: for every unvisited land cell, DFS returns the size of its island (1 + sizes of
#       the neighbours). Keep the maximum.
# Time: O(m*n)   Space: O(m*n)
def max_area_of_island_brute(grid):
    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return 0
        if grid[r][c] == 0 or visited[r][c]:
            return 0
        visited[r][c] = True
        return 1 + dfs(r + 1, c) + dfs(r - 1, c) + dfs(r, c + 1) + dfs(r, c - 1)

    best = 0
    for r in range(rows):
        for c in range(cols):
            best = max(best, dfs(r, c))
    return best


# ---------------- Approach 2: Optimal (iterative DFS with a stack, sink land in place) ----------------
# Idea: use an explicit stack instead of recursion, and set visited land to 0 so no extra
#       visited grid is needed.
# Time: O(m*n)   Space: O(m*n) worst case stack
def max_area_of_island_optimal(grid):
    rows, cols = len(grid), len(grid[0])
    best = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                area = 0
                stack = [(r, c)]
                grid[r][c] = 0
                while stack:
                    cr, cc = stack.pop()
                    area += 1
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = cr + dr, cc + dc
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                            grid[nr][nc] = 0
                            stack.append((nr, nc))
                best = max(best, area)
    return best


# ---------------- Test ----------------
if __name__ == "__main__":
    grid = [[0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
            [0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0],
            [0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0]]      # expected 6
    print("Brute  :", max_area_of_island_brute([r[:] for r in grid]))
    print("Optimal:", max_area_of_island_optimal([r[:] for r in grid]))

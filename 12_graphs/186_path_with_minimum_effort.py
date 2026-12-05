"""
#186  Path With Minimum Effort   [Medium | Should]
Category : Graphs  ->  Shortest Path / MST
Link     : https://leetcode.com/problems/path-with-minimum-effort/
Problem  : Walk from top-left to bottom-right of a height grid. Effort of a route = the biggest height difference between consecutive cells. Minimise it.

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/186_path_with_minimum_effort.py
"""

# ---------------- Approach 1: Brute Force (try every simple path with backtracking) ----------------
# Idea: DFS over ALL paths that never revisit a cell, tracking the largest height jump so far.
#       Keep the smallest "largest jump" among the paths that reach the goal.
# Time: exponential   Space: O(m*n)
def minimum_effort_path_brute(heights):
    rows, cols = len(heights), len(heights[0])
    visited = [[False] * cols for _ in range(rows)]
    best = float("inf")

    def dfs(r, c, effort):
        nonlocal best
        if effort >= best:                  # cannot improve -> prune
            return
        if r == rows - 1 and c == cols - 1:
            best = effort
            return
        visited[r][c] = True
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:
                dfs(nr, nc, max(effort, abs(heights[nr][nc] - heights[r][c])))
        visited[r][c] = False               # backtrack

    dfs(0, 0, 0)
    return best


# ---------------- Approach 2: Optimal (Dijkstra where "distance" = largest jump so far) ----------------
# Idea: Dijkstra, but instead of adding edge costs we take the MAX of the path's jumps.
#       Always expand the cell with the smallest effort so far.
# Time: O(m*n log(m*n))   Space: O(m*n)
import heapq


def minimum_effort_path_optimal(heights):
    rows, cols = len(heights), len(heights[0])
    effort = [[float("inf")] * cols for _ in range(rows)]
    effort[0][0] = 0
    heap = [(0, 0, 0)]                      # (effort, row, col)
    while heap:
        e, r, c = heapq.heappop(heap)
        if r == rows - 1 and c == cols - 1:
            return e
        if e > effort[r][c]:                # stale entry
            continue
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                new_effort = max(e, abs(heights[nr][nc] - heights[r][c]))
                if new_effort < effort[nr][nc]:
                    effort[nr][nc] = new_effort
                    heapq.heappush(heap, (new_effort, nr, nc))
    return 0


# ---------------- Test ----------------
if __name__ == "__main__":
    tests = [[[1, 2, 2], [3, 8, 2], [5, 3, 5]], [[1, 2, 3], [3, 8, 4], [5, 3, 5]],
             [[1, 2, 1, 1, 1], [1, 2, 1, 2, 1], [1, 2, 1, 2, 1], [1, 2, 1, 2, 1], [1, 1, 1, 2, 1]]]   # expected 2, 1, 0
    for heights in tests:
        print("Brute  :", minimum_effort_path_brute(heights))
        print("Optimal:", minimum_effort_path_optimal(heights))

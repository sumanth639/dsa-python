"""
#188  Swim in Rising Water   [Hard | Stretch]
Category : Graphs  ->  Shortest Path / MST
Link     : https://leetcode.com/problems/swim-in-rising-water/
Problem  : Water rises over time; at time t you can swim through cells with elevation <= t. Least time to go from top-left to bottom-right?

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/188_swim_in_rising_water.py
"""

# ---------------- Approach 1: Brute Force (try each time t, BFS to test reachability) ----------------
# Idea: for t = 0, 1, 2, ... run a BFS that only steps onto cells with elevation <= t.
#       The first t for which the bottom-right is reachable is the answer.
# Time: O(n^2 * maxElevation)   Space: O(n^2)
def swim_in_water_brute(grid):
    n = len(grid)

    def reachable(t):
        if grid[0][0] > t:
            return False
        seen = {(0, 0)}
        queue = [(0, 0)]
        while queue:
            r, c = queue.pop(0)
            if (r, c) == (n - 1, n - 1):
                return True
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in seen and grid[nr][nc] <= t:
                    seen.add((nr, nc))
                    queue.append((nr, nc))
        return False

    t = 0
    while not reachable(t):
        t += 1
    return t


# ---------------- Approach 2: Optimal (Dijkstra: minimise the highest cell on the route) ----------------
# Idea: the time needed for a route = the highest elevation on it. Dijkstra with a min-heap
#       always extends the route whose highest point is lowest so far.
# Time: O(n^2 log n)   Space: O(n^2)
import heapq


def swim_in_water_optimal(grid):
    n = len(grid)
    heap = [(grid[0][0], 0, 0)]             # (highest elevation on the route so far, row, col)
    seen = {(0, 0)}
    while heap:
        height, r, c = heapq.heappop(heap)
        if (r, c) == (n - 1, n - 1):
            return height
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in seen:
                seen.add((nr, nc))
                heapq.heappush(heap, (max(height, grid[nr][nc]), nr, nc))
    return -1


# ---------------- Test ----------------
if __name__ == "__main__":
    tests = [[[0, 2], [1, 3]],
             [[0, 1, 2, 3, 4], [24, 23, 22, 21, 5], [12, 13, 14, 15, 16], [11, 17, 18, 19, 20], [10, 9, 8, 7, 6]]]   # expected 3, 16
    for grid in tests:
        print("Brute  :", swim_in_water_brute(grid))
        print("Optimal:", swim_in_water_optimal(grid))

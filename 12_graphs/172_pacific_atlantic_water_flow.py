"""
#172  Pacific Atlantic Water Flow   [Medium | Should]
Category : Graphs  ->  BFS / DFS on Grid
Link     : https://leetcode.com/problems/pacific-atlantic-water-flow/
Problem  : Water flows to neighbours of equal or lower height. Return cells that can reach BOTH the Pacific (top/left edges) and Atlantic (bottom/right edges).

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/172_pacific_atlantic_water_flow.py
"""

# ---------------- Approach 1: Brute Force (DFS from every cell) ----------------
# Idea: for each cell, run a DFS that walks downhill (to equal or lower neighbours) and
#       checks whether it can reach a Pacific edge and an Atlantic edge.
# Time: O((m*n)^2)   Space: O(m*n)
def pacific_atlantic_brute(heights):
    rows, cols = len(heights), len(heights[0])

    def reaches_both(start_r, start_c):
        visited = set()
        pacific = atlantic = False
        stack = [(start_r, start_c)]
        visited.add((start_r, start_c))
        while stack:
            r, c = stack.pop()
            if r == 0 or c == 0:
                pacific = True
            if r == rows - 1 or c == cols - 1:
                atlantic = True
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited \
                        and heights[nr][nc] <= heights[r][c]:
                    visited.add((nr, nc))
                    stack.append((nr, nc))
        return pacific and atlantic

    return [[r, c] for r in range(rows) for c in range(cols) if reaches_both(r, c)]


# ---------------- Approach 2: Optimal (reverse the flow: climb UPHILL from each ocean) ----------------
# Idea: instead of asking "where does water from each cell go?", start at the ocean edges
#       and walk UPHILL (to equal or higher cells). The cells reached from the Pacific and
#       the cells reached from the Atlantic - their intersection is the answer.
# Time: O(m*n)   Space: O(m*n)
def pacific_atlantic_optimal(heights):
    rows, cols = len(heights), len(heights[0])

    def climb(starts):
        seen = set(starts)
        stack = list(starts)
        while stack:
            r, c = stack.pop()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in seen \
                        and heights[nr][nc] >= heights[r][c]:
                    seen.add((nr, nc))
                    stack.append((nr, nc))
        return seen

    pacific_starts = [(r, 0) for r in range(rows)] + [(0, c) for c in range(cols)]
    atlantic_starts = [(r, cols - 1) for r in range(rows)] + [(rows - 1, c) for c in range(cols)]
    both = climb(pacific_starts) & climb(atlantic_starts)
    return [[r, c] for r, c in both]


# ---------------- Test ----------------
if __name__ == "__main__":
    heights = [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]
    # expected [[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]
    print("Brute  :", sorted(pacific_atlantic_brute(heights)))
    print("Optimal:", sorted(pacific_atlantic_optimal(heights)))

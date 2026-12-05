"""
#166  Flood Fill   [Easy | Must]
Category : Graphs  ->  BFS / DFS on Grid
Link     : https://leetcode.com/problems/flood-fill/
Problem  : Flood fill: starting at pixel (sr, sc), change its colour and all connected same-coloured pixels to a new colour.

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/166_flood_fill.py
"""

# ---------------- Approach 1: Brute Force (Recursive DFS) ----------------
# Idea: paint the pixel, then recursively paint its 4 neighbours if they have the old colour.
# Time: O(m*n)   Space: O(m*n) recursion in the worst case
def flood_fill_brute(image, sr, sc, color):
    old = image[sr][sc]
    if old == color:                        # nothing to do (and avoids an endless loop)
        return image
    rows, cols = len(image), len(image[0])

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or image[r][c] != old:
            return
        image[r][c] = color                 # paint it
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    dfs(sr, sc)
    return image


# ---------------- Approach 2: Optimal (Iterative BFS with a queue) ----------------
# Idea: same spreading, but with a queue instead of recursion - no risk of "recursion too deep".
# Time: O(m*n)   Space: O(m*n)
def flood_fill_optimal(image, sr, sc, color):
    old = image[sr][sc]
    if old == color:
        return image
    rows, cols = len(image), len(image[0])
    queue = [(sr, sc)]
    image[sr][sc] = color
    while queue:
        r, c = queue.pop(0)
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and image[nr][nc] == old:
                image[nr][nc] = color       # paint when queued so it is never queued twice
                queue.append((nr, nc))
    return image


# ---------------- Test ----------------
if __name__ == "__main__":
    image = [[1, 1, 1], [1, 1, 0], [1, 0, 1]]       # expected [[2,2,2],[2,2,0],[2,0,1]]
    print("Brute  :", flood_fill_brute([r[:] for r in image], 1, 1, 2))
    print("Optimal:", flood_fill_optimal([r[:] for r in image], 1, 1, 2))

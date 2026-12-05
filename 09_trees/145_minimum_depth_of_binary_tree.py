"""
#145  Minimum Depth of Binary Tree   [Easy | Must]
Category : Trees  ->  BFS / Level Order
Link     : https://leetcode.com/problems/minimum-depth-of-binary-tree/
Problem  : Return the minimum depth (shortest path from the root down to a LEAF node).

How to run (open a terminal inside the "python" folder):
    python3 09_trees/145_minimum_depth_of_binary_tree.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (Recursion / DFS) ----------------
# Idea: if a node has only one child, we MUST go through that child (a leaf is needed).
#       Otherwise take 1 + the smaller depth of the two sides.
# Time: O(n)   Space: O(h)
def min_depth_brute(root):
    if root is None:
        return 0
    if root.left is None:
        return 1 + min_depth_brute(root.right)
    if root.right is None:
        return 1 + min_depth_brute(root.left)
    return 1 + min(min_depth_brute(root.left), min_depth_brute(root.right))


# ---------------- Approach 2: Optimal (BFS, stop at the first leaf) ----------------
# Idea: going level by level, the FIRST leaf we meet is on the shortest path - stop there.
#       This can skip most of a big tree.
# Time: O(n) worst case, often much less   Space: O(w)
def min_depth_optimal(root):
    if root is None:
        return 0
    queue = [(root, 1)]                     # (node, depth)
    while queue:
        node, depth = queue.pop(0)
        if node.left is None and node.right is None:    # first leaf found
            return depth
        if node.left:
            queue.append((node.left, depth + 1))
        if node.right:
            queue.append((node.right, depth + 1))


# ---------------- Test ----------------
if __name__ == "__main__":
    for arr in ([3, 9, 20, None, None, 15, 7], [2, None, 3, None, 4, None, 5, None, 6]):   # expected 2, 5
        print("Brute  :", min_depth_brute(build_tree(arr)))
        print("Optimal:", min_depth_optimal(build_tree(arr)))

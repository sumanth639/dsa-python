"""
#135  Maximum Depth of Binary Tree   [Easy | Must]
Category : Trees  ->  DFS Traversals & Properties
Link     : https://leetcode.com/problems/maximum-depth-of-binary-tree/
Problem  : Return the maximum depth (number of nodes on the longest root-to-leaf path).

How to run (open a terminal inside the "python" folder):
    python3 09_trees/135_maximum_depth_of_binary_tree.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (Recursion / DFS) ----------------
# Idea: depth of a node = 1 + the bigger depth of its two children.
# Time: O(n)   Space: O(h) recursion
def max_depth_brute(root):
    if root is None:
        return 0
    return 1 + max(max_depth_brute(root.left), max_depth_brute(root.right))


# ---------------- Approach 2: Optimal (Iterative BFS, count the levels) ----------------
# Idea: process the tree level by level with a queue; the number of levels is the depth.
#       No recursion, so a very deep tree cannot overflow the call stack.
# Time: O(n)   Space: O(w) (w = widest level)
def max_depth_optimal(root):
    if root is None:
        return 0
    depth = 0
    queue = [root]
    while queue:
        depth += 1
        next_level = []
        for node in queue:                  # everything in 'queue' is on the same level
            if node.left:
                next_level.append(node.left)
            if node.right:
                next_level.append(node.right)
        queue = next_level
    return depth


# ---------------- Test ----------------
if __name__ == "__main__":
    root = build_tree([3, 9, 20, None, None, 15, 7])        # expected 3
    print("Brute  :", max_depth_brute(root))
    print("Optimal:", max_depth_optimal(root))

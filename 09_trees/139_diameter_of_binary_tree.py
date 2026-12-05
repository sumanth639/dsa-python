"""
#139  Diameter of Binary Tree   [Easy | Must]
Category : Trees  ->  DFS Traversals & Properties
Link     : https://leetcode.com/problems/diameter-of-binary-tree/
Problem  : Return the diameter of a binary tree (the number of EDGES on the longest path between any two nodes).

How to run (open a terminal inside the "python" folder):
    python3 09_trees/139_diameter_of_binary_tree.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force ----------------
# Idea: for EVERY node, the longest path bending at that node = height(left) + height(right).
#       Compute both heights from scratch for each node, keep the maximum.
# Time: O(n^2)   Space: O(h)
def diameter_brute(root):
    def height(node):
        if node is None:
            return 0
        return 1 + max(height(node.left), height(node.right))

    if root is None:
        return 0
    through_root = height(root.left) + height(root.right)
    return max(through_root, diameter_brute(root.left), diameter_brute(root.right))


# ---------------- Approach 2: Optimal (one DFS that returns heights) ----------------
# Idea: while computing a node's height, we already know both child heights, so we can
#       update the best diameter at the same time. Each node is visited just once.
# Time: O(n)   Space: O(h)
def diameter_optimal(root):
    best = 0

    def height(node):
        nonlocal best
        if node is None:
            return 0
        left = height(node.left)
        right = height(node.right)
        best = max(best, left + right)      # longest path that bends at this node
        return 1 + max(left, right)

    height(root)
    return best


# ---------------- Test ----------------
if __name__ == "__main__":
    root = build_tree([1, 2, 3, 4, 5])      # expected 3 (4-2-1-3)
    print("Brute  :", diameter_brute(root))
    print("Optimal:", diameter_optimal(root))

"""
#140  Balanced Binary Tree   [Easy | Must]
Category : Trees  ->  DFS Traversals & Properties
Link     : https://leetcode.com/problems/balanced-binary-tree/
Problem  : Is a binary tree height-balanced (every node's subtree heights differ by at most 1)?

How to run (open a terminal inside the "python" folder):
    python3 09_trees/140_balanced_binary_tree.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (top-down, recompute heights) ----------------
# Idea: at every node compute the left and right heights, compare them, and then check the
#       children too. Heights are recomputed many times.
# Time: O(n^2) worst case   Space: O(h)
def is_balanced_brute(root):
    def height(node):
        if node is None:
            return 0
        return 1 + max(height(node.left), height(node.right))

    if root is None:
        return True
    if abs(height(root.left) - height(root.right)) > 1:
        return False
    return is_balanced_brute(root.left) and is_balanced_brute(root.right)


# ---------------- Approach 2: Optimal (bottom-up, return -1 for "unbalanced") ----------------
# Idea: one DFS returns the height, or -1 as soon as a subtree is unbalanced.
#       The -1 bubbles up so we stop early; each node is visited only once.
# Time: O(n)   Space: O(h)
def is_balanced_optimal(root):
    def check(node):
        if node is None:
            return 0
        left = check(node.left)
        if left == -1:
            return -1
        right = check(node.right)
        if right == -1:
            return -1
        if abs(left - right) > 1:
            return -1
        return 1 + max(left, right)

    return check(root) != -1


# ---------------- Test ----------------
if __name__ == "__main__":
    for arr in ([3, 9, 20, None, None, 15, 7], [1, 2, 2, 3, 3, None, None, 4, 4]):   # expected True, False
        print("Brute  :", is_balanced_brute(build_tree(arr)))
        print("Optimal:", is_balanced_optimal(build_tree(arr)))

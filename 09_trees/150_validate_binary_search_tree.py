"""
#150  Validate Binary Search Tree   [Medium | Must]
Category : Trees  ->  Binary Search Tree
Link     : https://leetcode.com/problems/validate-binary-search-tree/
Problem  : Is a binary tree a valid binary search tree?

How to run (open a terminal inside the "python" folder):
    python3 09_trees/150_validate_binary_search_tree.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (check whole subtrees at every node) ----------------
# Idea: a node is fine only if EVERY value in its left subtree is smaller and EVERY value
#       in its right subtree is bigger. Scan both subtrees for each node.
# Time: O(n^2)   Space: O(h)
def is_valid_bst_brute(root):
    def all_nodes(node):
        return [] if node is None else all_nodes(node.left) + [node.val] + all_nodes(node.right)

    if root is None:
        return True
    if any(v >= root.val for v in all_nodes(root.left)):
        return False
    if any(v <= root.val for v in all_nodes(root.right)):
        return False
    return is_valid_bst_brute(root.left) and is_valid_bst_brute(root.right)


# ---------------- Approach 2: Optimal (pass down a valid range) ----------------
# Idea: every node must lie strictly between a lower and an upper limit. Going left the
#       upper limit becomes the parent's value; going right the lower limit does.
# Time: O(n)   Space: O(h)
def is_valid_bst_optimal(root):
    def check(node, low, high):
        if node is None:
            return True
        if not (low < node.val < high):
            return False
        return check(node.left, low, node.val) and check(node.right, node.val, high)

    return check(root, float("-inf"), float("inf"))


# ---------------- Test ----------------
if __name__ == "__main__":
    for arr in ([2, 1, 3], [5, 1, 4, None, None, 3, 6]):    # expected True, False
        print("Brute  :", is_valid_bst_brute(build_tree(arr)))
        print("Optimal:", is_valid_bst_optimal(build_tree(arr)))

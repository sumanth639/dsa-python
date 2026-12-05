"""
#137  Same Tree   [Easy | Must]
Category : Trees  ->  DFS Traversals & Properties
Link     : https://leetcode.com/problems/same-tree/
Problem  : Are two binary trees identical (same shape and same values)?

How to run (open a terminal inside the "python" folder):
    python3 09_trees/137_same_tree.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (serialize both trees, compare the strings) ----------------
# Idea: turn each tree into a string that includes "null" markers for missing children.
#       Identical trees give identical strings.
# Time: O(n)   Space: O(n)
def is_same_tree_brute(p, q):
    def serialize(node):
        if node is None:
            return "null,"
        return str(node.val) + "," + serialize(node.left) + serialize(node.right)

    return serialize(p) == serialize(q)


# ---------------- Approach 2: Optimal (Recursion comparing node by node) ----------------
# Idea: two trees are the same if their roots match AND their left subtrees match
#       AND their right subtrees match. Stop at the first difference.
# Time: O(n) (stops early)   Space: O(h)
def is_same_tree_optimal(p, q):
    if p is None and q is None:             # both empty -> same
        return True
    if p is None or q is None:              # only one is empty -> different
        return False
    if p.val != q.val:
        return False
    return is_same_tree_optimal(p.left, q.left) and is_same_tree_optimal(p.right, q.right)


# ---------------- Test ----------------
if __name__ == "__main__":
    for a, b in (([1, 2, 3], [1, 2, 3]), ([1, 2], [1, None, 2])):   # expected True, False
        print("Brute  :", is_same_tree_brute(build_tree(a), build_tree(b)))
        print("Optimal:", is_same_tree_optimal(build_tree(a), build_tree(b)))

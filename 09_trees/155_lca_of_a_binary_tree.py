"""
#155  LCA of a Binary Tree   [Medium | Must]
Category : Trees  ->  Construction / LCA / Serialize
Link     : https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/
Problem  : Find the lowest common ancestor (LCA) of two nodes in a normal binary tree.

How to run (open a terminal inside the "python" folder):
    python3 09_trees/155_lca_of_a_binary_tree.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (compare the root-to-node paths) ----------------
# Idea: find the path from the root to p and the path to q (DFS). The LAST node that
#       appears in both paths is the LCA.
# Time: O(n)   Space: O(n)
def lca_brute(root, p, q):
    def find_path(node, target, path):
        if node is None:
            return False
        path.append(node)
        if node is target:
            return True
        if find_path(node.left, target, path) or find_path(node.right, target, path):
            return True
        path.pop()                          # target is not below this node -> backtrack
        return False

    path_p, path_q = [], []
    find_path(root, p, path_p)
    find_path(root, q, path_q)
    lca = None
    for a, b in zip(path_p, path_q):
        if a is b:
            lca = a
        else:
            break
    return lca


# ---------------- Approach 2: Optimal (one recursive pass) ----------------
# Idea: ask each subtree "do you contain p or q?". If p and q are found in DIFFERENT
#       subtrees of a node, that node is the LCA. If only one side answers, pass it up.
# Time: O(n)   Space: O(h)
def lca_optimal(root, p, q):
    if root is None or root is p or root is q:
        return root                         # found one of them (or hit the bottom)
    left = lca_optimal(root.left, p, q)
    right = lca_optimal(root.right, p, q)
    if left and right:                      # one in each side -> this node is the LCA
        return root
    return left if left else right


# ---------------- Test ----------------
def find_node(node, value):
    """Helper: find the node holding 'value' (searches the whole tree)."""
    if node is None:
        return None
    if node.val == value:
        return node
    return find_node(node.left, value) or find_node(node.right, value)


if __name__ == "__main__":
    root = build_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    for a, b in ((5, 1), (5, 4)):           # expected 3, 5
        p, q = find_node(root, a), find_node(root, b)
        print("Brute  :", lca_brute(root, p, q).val)
        print("Optimal:", lca_optimal(root, p, q).val)

"""
#152  LCA of a Binary Search Tree   [Medium | Should]
Category : Trees  ->  Binary Search Tree
Link     : https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/
Problem  : Find the lowest common ancestor (LCA) of two nodes in a binary SEARCH tree.

How to run (open a terminal inside the "python" folder):
    python3 09_trees/152_lca_of_a_binary_search_tree.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (compare the root-to-node paths) ----------------
# Idea: write down the path from the root to p and the path from the root to q.
#       The LAST node the two paths share is the LCA.
# Time: O(h)   Space: O(h)
def lca_bst_brute(root, p, q):
    def path_to(target):
        path = []
        node = root
        while node:
            path.append(node)
            if target.val < node.val:
                node = node.left
            elif target.val > node.val:
                node = node.right
            else:
                break
        return path

    path_p, path_q = path_to(p), path_to(q)
    lca = None
    for a, b in zip(path_p, path_q):
        if a is b:
            lca = a                         # still the same node -> keep going
        else:
            break
    return lca


# ---------------- Approach 2: Optimal (use the BST ordering, walk down once) ----------------
# Idea: if both values are smaller than the current node go left, if both are bigger go
#       right. The first node where they split (or equal one of them) is the LCA.
# Time: O(h)   Space: O(1)
def lca_bst_optimal(root, p, q):
    node = root
    while node:
        if p.val < node.val and q.val < node.val:
            node = node.left
        elif p.val > node.val and q.val > node.val:
            node = node.right
        else:
            return node                     # split point
    return None


# ---------------- Test ----------------
def find(node, value):
    """Helper: return the node holding 'value'."""
    while node and node.val != value:
        node = node.left if value < node.val else node.right
    return node


if __name__ == "__main__":
    root = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    for a, b in ((2, 8), (2, 4)):           # expected 6, 2
        p, q = find(root, a), find(root, b)
        print("Brute  :", lca_bst_brute(root, p, q).val)
        print("Optimal:", lca_bst_optimal(root, p, q).val)

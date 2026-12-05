"""
#151  Kth Smallest Element in a BST   [Medium | Must]
Category : Trees  ->  Binary Search Tree
Link     : https://leetcode.com/problems/kth-smallest-element-in-a-bst/
Problem  : Return the kth smallest value in a binary search tree (1-indexed).

How to run (open a terminal inside the "python" folder):
    python3 09_trees/151_kth_smallest_element_in_a_bst.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (full inorder list) ----------------
# Idea: inorder traversal of a BST gives sorted values. Build the whole list, take index k-1.
# Time: O(n)   Space: O(n)
def kth_smallest_brute(root, k):
    values = []

    def inorder(node):
        if node is None:
            return
        inorder(node.left)
        values.append(node.val)
        inorder(node.right)

    inorder(root)
    return values[k - 1]


# ---------------- Approach 2: Optimal (iterative inorder, stop at k) ----------------
# Idea: do the inorder walk with a stack but stop as soon as the kth node is reached -
#       no need to visit (or store) the rest of the tree.
# Time: O(h + k)   Space: O(h)
def kth_smallest_optimal(root, k):
    stack = []
    current = root
    while current or stack:
        while current:
            stack.append(current)
            current = current.left
        current = stack.pop()
        k -= 1
        if k == 0:                          # this is the kth node in sorted order
            return current.val
        current = current.right
    return -1


# ---------------- Test ----------------
if __name__ == "__main__":
    root = build_tree([5, 3, 6, 2, 4, None, None, 1])
    for k in (1, 3):                        # expected 1, 3
        print("Brute  :", kth_smallest_brute(root, k))
        print("Optimal:", kth_smallest_optimal(root, k))

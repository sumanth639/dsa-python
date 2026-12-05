"""
#153  Insert into a BST   [Medium | Should]
Category : Trees  ->  Binary Search Tree
Link     : https://leetcode.com/problems/insert-into-a-binary-search-tree/
Problem  : Insert a value into a binary search tree and return the root.

How to run (open a terminal inside the "python" folder):
    python3 09_trees/153_insert_into_a_bst.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import TreeNode, build_tree, tree_to_array

# ---------------- Approach 1: Brute Force (Recursion) ----------------
# Idea: go left if the value is smaller, right if bigger; place a new node at the empty spot.
# Time: O(h)   Space: O(h) recursion
def insert_into_bst_brute(root, val):
    if root is None:
        return TreeNode(val)
    if val < root.val:
        root.left = insert_into_bst_brute(root.left, val)
    else:
        root.right = insert_into_bst_brute(root.right, val)
    return root


# ---------------- Approach 2: Optimal (Iterative, O(1) extra space) ----------------
# Idea: same walk with a loop. Stop when the next child slot is empty and attach the node there.
# Time: O(h)   Space: O(1)
def insert_into_bst_optimal(root, val):
    new_node = TreeNode(val)
    if root is None:
        return new_node
    current = root
    while True:
        if val < current.val:
            if current.left is None:
                current.left = new_node
                break
            current = current.left
        else:
            if current.right is None:
                current.right = new_node
                break
            current = current.right
    return root


# ---------------- Test ----------------
if __name__ == "__main__":
    arr = [4, 2, 7, 1, 3]                   # insert 5 -> expected [4, 2, 7, 1, 3, 5]
    print("Brute  :", tree_to_array(insert_into_bst_brute(build_tree(arr), 5)))
    print("Optimal:", tree_to_array(insert_into_bst_optimal(build_tree(arr), 5)))

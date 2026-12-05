"""
#156  Construct Binary Tree from Preorder and Inorder   [Medium | Must]
Category : Trees  ->  Construction / LCA / Serialize
Link     : https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
Problem  : Build a binary tree from its preorder and inorder traversals.

How to run (open a terminal inside the "python" folder):
    python3 09_trees/156_construct_binary_tree_from_preorder_and_inorder.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import TreeNode, tree_to_array

# ---------------- Approach 1: Brute Force (search the inorder list for each root) ----------------
# Idea: the first preorder value is the root. Find it in the inorder list (a linear
#       search) - everything left of it is the left subtree, right of it the right subtree.
# Time: O(n^2)   Space: O(n)
def build_tree_brute(preorder, inorder):
    if not preorder:
        return None
    root_val = preorder[0]
    root = TreeNode(root_val)
    mid = inorder.index(root_val)           # linear search every time
    root.left = build_tree_brute(preorder[1:mid + 1], inorder[:mid])
    root.right = build_tree_brute(preorder[mid + 1:], inorder[mid + 1:])
    return root


# ---------------- Approach 2: Optimal (HashMap of inorder positions + index ranges) ----------------
# Idea: store value -> index of the inorder list once, so finding the root is O(1).
#       Use an advancing pointer into preorder (no list slicing).
# Time: O(n)   Space: O(n)
def build_tree_optimal(preorder, inorder):
    position = {value: i for i, value in enumerate(inorder)}
    pre_index = 0

    def build(low, high):                   # build from inorder[low..high]
        nonlocal pre_index
        if low > high:
            return None
        root_val = preorder[pre_index]
        pre_index += 1
        root = TreeNode(root_val)
        mid = position[root_val]
        root.left = build(low, mid - 1)     # left first (preorder order)
        root.right = build(mid + 1, high)
        return root

    return build(0, len(inorder) - 1)


# ---------------- Test ----------------
if __name__ == "__main__":
    preorder, inorder = [3, 9, 20, 15, 7], [9, 3, 15, 20, 7]    # expected [3, 9, 20, None, None, 15, 7]
    print("Brute  :", tree_to_array(build_tree_brute(preorder, inorder)))
    print("Optimal:", tree_to_array(build_tree_optimal(preorder, inorder)))

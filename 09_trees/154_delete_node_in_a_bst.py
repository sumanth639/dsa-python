"""
#154  Delete Node in a BST   [Medium | Should]
Category : Trees  ->  Binary Search Tree
Link     : https://leetcode.com/problems/delete-node-in-a-bst/
Problem  : Delete the node with the given key from a BST and return the (possibly new) root.

How to run (open a terminal inside the "python" folder):
    python3 09_trees/154_delete_node_in_a_bst.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import TreeNode, build_tree

# ---------------- Approach 1: Brute Force (inorder list, remove key, rebuild) ----------------
# Idea: write the BST as a sorted list, remove the key, then rebuild a fresh balanced BST.
#       (The shape changes, but it is a valid BST without the key.)
# Time: O(n)   Space: O(n)
def delete_node_brute(root, key):
    values = []

    def inorder(node):
        if node is None:
            return
        inorder(node.left)
        values.append(node.val)
        inorder(node.right)

    inorder(root)
    if key in values:
        values.remove(key)

    def build(low, high):
        if low > high:
            return None
        mid = (low + high) // 2
        node = TreeNode(values[mid])
        node.left = build(low, mid - 1)
        node.right = build(mid + 1, high)
        return node

    return build(0, len(values) - 1)


# ---------------- Approach 2: Optimal (standard BST deletion) ----------------
# Idea: find the node. 0 or 1 child -> replace it by that child.
#       2 children -> copy the INORDER SUCCESSOR (smallest value in the right subtree)
#       into this node, then delete that successor from the right subtree.
# Time: O(h)   Space: O(h)
def delete_node_optimal(root, key):
    if root is None:
        return None
    if key < root.val:
        root.left = delete_node_optimal(root.left, key)
    elif key > root.val:
        root.right = delete_node_optimal(root.right, key)
    else:
        if root.left is None:               # no left child -> right child takes its place
            return root.right
        if root.right is None:              # no right child -> left child takes its place
            return root.left
        successor = root.right
        while successor.left:               # smallest node of the right subtree
            successor = successor.left
        root.val = successor.val
        root.right = delete_node_optimal(root.right, successor.val)
    return root


# ---------------- Test ----------------
def inorder_list(node):
    return [] if node is None else inorder_list(node.left) + [node.val] + inorder_list(node.right)


if __name__ == "__main__":
    arr = [5, 3, 6, 2, 4, None, 7]          # delete 3 -> inorder expected [2, 4, 5, 6, 7]
    print("Brute  :", inorder_list(delete_node_brute(build_tree(arr), 3)))
    print("Optimal:", inorder_list(delete_node_optimal(build_tree(arr), 3)))

"""
#149  Convert Sorted Array to BST   [Easy | Must]
Category : Trees  ->  Binary Search Tree
Link     : https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/
Problem  : Convert a sorted array into a height-balanced binary search tree.

How to run (open a terminal inside the "python" folder):
    python3 09_trees/149_convert_sorted_array_to_bst.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import TreeNode

# ---------------- Approach 1: Brute Force (insert one by one into a BST) ----------------
# Idea: start with an empty BST and insert every number in order. Because the input is
#       sorted, this builds a very LOPSIDED tree (like a linked list) - valid BST, not balanced.
# Time: O(n^2)   Space: O(n)
def sorted_array_to_bst_brute(nums):
    def insert(node, value):
        if node is None:
            return TreeNode(value)
        if value < node.val:
            node.left = insert(node.left, value)
        else:
            node.right = insert(node.right, value)
        return node

    root = None
    for value in nums:
        root = insert(root, value)
    return root


# ---------------- Approach 2: Optimal (pick the middle as root, recurse) ----------------
# Idea: the middle element becomes the root, the left half builds the left subtree,
#       the right half builds the right subtree. Halving keeps the tree balanced.
# Time: O(n)   Space: O(log n) recursion
def sorted_array_to_bst_optimal(nums):
    def build(low, high):
        if low > high:
            return None
        mid = (low + high) // 2
        node = TreeNode(nums[mid])
        node.left = build(low, mid - 1)
        node.right = build(mid + 1, high)
        return node

    return build(0, len(nums) - 1)


# ---------------- Test ----------------
def inorder(node):
    return [] if node is None else inorder(node.left) + [node.val] + inorder(node.right)


def height(node):
    return 0 if node is None else 1 + max(height(node.left), height(node.right))


if __name__ == "__main__":
    nums = [-10, -3, 0, 5, 9]               # both are valid BSTs: inorder = the sorted array
    brute = sorted_array_to_bst_brute(nums)
    optimal = sorted_array_to_bst_optimal(nums)
    print("Brute  :", inorder(brute))
    print("Optimal:", inorder(optimal))
    print("Heights (brute vs optimal):", height(brute), height(optimal))     # 5 vs 3  (optimal is balanced)

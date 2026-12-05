"""
#134  Binary Tree Postorder Traversal   [Easy | Must]
Category : Trees  ->  DFS Traversals & Properties
Link     : https://leetcode.com/problems/binary-tree-postorder-traversal/
Problem  : Return the postorder traversal (left, right, root) of a binary tree.

How to run (open a terminal inside the "python" folder):
    python3 09_trees/134_binary_tree_postorder_traversal.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (Recursion) ----------------
# Idea: left subtree, then right subtree, and the node itself LAST.
# Time: O(n)   Space: O(h)
def postorder_brute(root):
    result = []

    def visit(node):
        if node is None:
            return
        visit(node.left)                    # 1) left
        visit(node.right)                   # 2) right
        result.append(node.val)             # 3) root

    visit(root)
    return result


# ---------------- Approach 2: Optimal (Iterative: reverse of "root, right, left") ----------------
# Idea: postorder (L, R, root) is the REVERSE of (root, R, L). So walk root-right-left
#       with a stack (like iterative preorder, but pushing left first) and reverse the result.
# Time: O(n)   Space: O(h)
def postorder_optimal(root):
    if root is None:
        return []
    result = []
    stack = [root]
    while stack:
        node = stack.pop()
        result.append(node.val)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)        # right is popped first
    return result[::-1]                     # reverse -> left, right, root


# ---------------- Test ----------------
if __name__ == "__main__":
    root = build_tree([1, 2, 3, 4, 5])      # expected [4, 5, 2, 3, 1]
    print("Brute  :", postorder_brute(root))
    print("Optimal:", postorder_optimal(root))

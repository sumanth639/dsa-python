"""
#133  Binary Tree Preorder Traversal   [Easy | Must]
Category : Trees  ->  DFS Traversals & Properties
Link     : https://leetcode.com/problems/binary-tree-preorder-traversal/
Problem  : Return the preorder traversal (root, left, right) of a binary tree.

How to run (open a terminal inside the "python" folder):
    python3 09_trees/133_binary_tree_preorder_traversal.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (Recursion) ----------------
# Idea: record the node first, then the left subtree, then the right subtree.
# Time: O(n)   Space: O(h)
def preorder_brute(root):
    result = []

    def visit(node):
        if node is None:
            return
        result.append(node.val)             # 1) root
        visit(node.left)                    # 2) left
        visit(node.right)                   # 3) right

    visit(root)
    return result


# ---------------- Approach 2: Optimal (Iterative with a stack) ----------------
# Idea: pop a node, record it, push its RIGHT child then its LEFT child
#       (so left is popped first).
# Time: O(n)   Space: O(h)
def preorder_optimal(root):
    if root is None:
        return []
    result = []
    stack = [root]
    while stack:
        node = stack.pop()
        result.append(node.val)
        if node.right:
            stack.append(node.right)        # pushed first -> visited last
        if node.left:
            stack.append(node.left)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    root = build_tree([1, 2, 3, 4, 5])      # expected [1, 2, 4, 5, 3]
    print("Brute  :", preorder_brute(root))
    print("Optimal:", preorder_optimal(root))

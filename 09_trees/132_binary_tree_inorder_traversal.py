"""
#132  Binary Tree Inorder Traversal   [Easy | Must]
Category : Trees  ->  DFS Traversals & Properties
Link     : https://leetcode.com/problems/binary-tree-inorder-traversal/
Problem  : Return the inorder traversal (left, root, right) of a binary tree.

How to run (open a terminal inside the "python" folder):
    python3 09_trees/132_binary_tree_inorder_traversal.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (Recursion) ----------------
# Idea: visit left subtree, then the node, then the right subtree - the function calls itself.
# Time: O(n)   Space: O(h) recursion (h = tree height)
def inorder_brute(root):
    result = []

    def visit(node):
        if node is None:
            return
        visit(node.left)                    # 1) left
        result.append(node.val)             # 2) root
        visit(node.right)                   # 3) right

    visit(root)
    return result


# ---------------- Approach 2: Optimal (Iterative with a stack) ----------------
# Idea: do the same walk without recursion. Go as far left as possible (pushing nodes),
#       then pop a node, record it, and move to its right child.
# Time: O(n)   Space: O(h)
def inorder_optimal(root):
    result = []
    stack = []
    current = root
    while current or stack:
        while current:                      # go left as far as possible
            stack.append(current)
            current = current.left
        current = stack.pop()               # the leftmost unvisited node
        result.append(current.val)
        current = current.right             # now handle its right subtree
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    root = build_tree([1, None, 2, 3])      # expected [1, 3, 2]
    print("Brute  :", inorder_brute(root))
    print("Optimal:", inorder_optimal(root))

"""
#136  Invert Binary Tree   [Easy | Must]
Category : Trees  ->  DFS Traversals & Properties
Link     : https://leetcode.com/problems/invert-binary-tree/
Problem  : Invert (mirror) a binary tree: swap the left and right child of every node.

How to run (open a terminal inside the "python" folder):
    python3 09_trees/136_invert_binary_tree.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree, tree_to_array

# ---------------- Approach 1: Brute Force (Recursion / DFS) ----------------
# Idea: swap the two children of a node, then invert each child subtree.
# Time: O(n)   Space: O(h)
def invert_tree_brute(root):
    if root is None:
        return None
    root.left, root.right = root.right, root.left   # swap
    invert_tree_brute(root.left)
    invert_tree_brute(root.right)
    return root


# ---------------- Approach 2: Optimal (Iterative BFS) ----------------
# Idea: put nodes in a queue; for each node swap its children and queue the children.
# Time: O(n)   Space: O(w)
def invert_tree_optimal(root):
    if root is None:
        return None
    queue = [root]
    while queue:
        node = queue.pop(0)
        node.left, node.right = node.right, node.left
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return root


# ---------------- Test ----------------
if __name__ == "__main__":
    arr = [4, 2, 7, 1, 3, 6, 9]             # expected [4, 7, 2, 9, 6, 3, 1]
    print("Brute  :", tree_to_array(invert_tree_brute(build_tree(arr))))
    print("Optimal:", tree_to_array(invert_tree_optimal(build_tree(arr))))

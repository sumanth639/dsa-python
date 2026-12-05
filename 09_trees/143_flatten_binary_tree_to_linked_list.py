"""
#143  Flatten Binary Tree to Linked List   [Medium | Should]
Category : Trees  ->  DFS Traversals & Properties
Link     : https://leetcode.com/problems/flatten-binary-tree-to-linked-list/
Problem  : Flatten a binary tree into a linked list in-place (using the right pointers, in preorder).

How to run (open a terminal inside the "python" folder):
    python3 09_trees/143_flatten_binary_tree_to_linked_list.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (preorder list, then relink) ----------------
# Idea: collect all nodes in preorder into a list, then make every node's left = None
#       and right = the next node in the list.
# Time: O(n)   Space: O(n)
def flatten_brute(root):
    nodes = []

    def preorder(node):
        if node is None:
            return
        nodes.append(node)
        preorder(node.left)
        preorder(node.right)

    preorder(root)
    for i in range(len(nodes) - 1):
        nodes[i].left = None
        nodes[i].right = nodes[i + 1]
    return root


# ---------------- Approach 2: Optimal (Morris-style, O(1) extra space) ----------------
# Idea: for a node with a left child, find the RIGHTMOST node of that left subtree and
#       attach the node's right subtree there. Then move the left subtree to the right.
# Time: O(n)   Space: O(1)
def flatten_optimal(root):
    current = root
    while current:
        if current.left:
            rightmost = current.left
            while rightmost.right:          # last node of the left subtree
                rightmost = rightmost.right
            rightmost.right = current.right # old right subtree hangs below it
            current.right = current.left    # left subtree becomes the right subtree
            current.left = None
        current = current.right
    return root


# ---------------- Test ----------------
def chain(root):
    """Read the flattened tree down the right pointers."""
    out = []
    while root:
        out.append(root.val)
        root = root.right
    return out


if __name__ == "__main__":
    arr = [1, 2, 5, 3, 4, None, 6]          # expected [1, 2, 3, 4, 5, 6]
    print("Brute  :", chain(flatten_brute(build_tree(arr))))
    print("Optimal:", chain(flatten_optimal(build_tree(arr))))

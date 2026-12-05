"""
#146  Binary Tree Level Order Traversal   [Medium | Must]
Category : Trees  ->  BFS / Level Order
Link     : https://leetcode.com/problems/binary-tree-level-order-traversal/
Problem  : Return the level order traversal of a binary tree (list of values for each level, left to right).

How to run (open a terminal inside the "python" folder):
    python3 09_trees/146_binary_tree_level_order_traversal.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (visit the whole tree once per level) ----------------
# Idea: find the tree's height first. Then for every level number, walk the WHOLE tree
#       and collect the nodes whose depth equals that level.
# Time: O(n * h)   Space: O(n)
def level_order_brute(root):
    def height(node):
        return 0 if node is None else 1 + max(height(node.left), height(node.right))

    def collect(node, depth, target, out):
        if node is None:
            return
        if depth == target:
            out.append(node.val)
        collect(node.left, depth + 1, target, out)
        collect(node.right, depth + 1, target, out)

    result = []
    for level in range(height(root)):
        values = []
        collect(root, 0, level, values)
        result.append(values)
    return result


# ---------------- Approach 2: Optimal (BFS with a queue) ----------------
# Idea: keep a queue. For each round, handle exactly the nodes currently in the queue
#       (= one level) and add their children for the next round.
# Time: O(n)   Space: O(w)
def level_order_optimal(root):
    if root is None:
        return []
    result = []
    queue = [root]
    while queue:
        level_values = []
        next_queue = []
        for node in queue:                  # all nodes of the current level
            level_values.append(node.val)
            if node.left:
                next_queue.append(node.left)
            if node.right:
                next_queue.append(node.right)
        result.append(level_values)
        queue = next_queue
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    root = build_tree([3, 9, 20, None, None, 15, 7])        # expected [[3],[9,20],[15,7]]
    print("Brute  :", level_order_brute(root))
    print("Optimal:", level_order_optimal(root))

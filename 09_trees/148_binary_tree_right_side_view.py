"""
#148  Binary Tree Right Side View   [Medium | Must]
Category : Trees  ->  BFS / Level Order
Link     : https://leetcode.com/problems/binary-tree-right-side-view/
Problem  : Return the values you can see when looking at the tree from its right side (top to bottom).

How to run (open a terminal inside the "python" folder):
    python3 09_trees/148_binary_tree_right_side_view.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (level order, take the LAST node of each level) ----------------
# Idea: do a BFS by levels; the rightmost node of every level is visible from the right.
# Time: O(n)   Space: O(w)
def right_side_view_brute(root):
    if root is None:
        return []
    result = []
    queue = [root]
    while queue:
        result.append(queue[-1].val)        # last node of this level
        next_queue = []
        for node in queue:
            if node.left:
                next_queue.append(node.left)
            if node.right:
                next_queue.append(node.right)
        queue = next_queue
    return result


# ---------------- Approach 2: Optimal (DFS visiting RIGHT child first) ----------------
# Idea: go right before left. The FIRST node we reach at each depth is the visible one,
#       so record a value only when depth == number of values saved so far.
# Time: O(n)   Space: O(h)
def right_side_view_optimal(root):
    result = []

    def dfs(node, depth):
        if node is None:
            return
        if depth == len(result):            # first time we reach this depth
            result.append(node.val)
        dfs(node.right, depth + 1)          # right first!
        dfs(node.left, depth + 1)

    dfs(root, 0)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    root = build_tree([1, 2, 3, None, 5, None, 4])          # expected [1, 3, 4]
    print("Brute  :", right_side_view_brute(root))
    print("Optimal:", right_side_view_optimal(root))

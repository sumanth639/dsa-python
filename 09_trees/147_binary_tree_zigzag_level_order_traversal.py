"""
#147  Binary Tree Zigzag Level Order Traversal   [Medium | Should]
Category : Trees  ->  BFS / Level Order
Link     : https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/
Problem  : Level order traversal in zigzag: left-to-right on one level, right-to-left on the next, and so on.

How to run (open a terminal inside the "python" folder):
    python3 09_trees/147_binary_tree_zigzag_level_order_traversal.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (normal level order, then reverse odd levels) ----------------
# Idea: do the plain level order first. Then reverse every level with an odd index.
# Time: O(n)   Space: O(n)
def zigzag_brute(root):
    if root is None:
        return []
    result = []
    queue = [root]
    while queue:
        result.append([node.val for node in queue])
        next_queue = []
        for node in queue:
            if node.left:
                next_queue.append(node.left)
            if node.right:
                next_queue.append(node.right)
        queue = next_queue
    for i in range(len(result)):
        if i % 2 == 1:                      # odd levels go right-to-left
            result[i].reverse()
    return result


# ---------------- Approach 2: Optimal (BFS with a direction flag) ----------------
# Idea: while building each level, place values at the front or back of the level list
#       depending on the direction, so no reversing pass is needed.
# Time: O(n)   Space: O(w)
from collections import deque


def zigzag_optimal(root):
    if root is None:
        return []
    result = []
    queue = [root]
    left_to_right = True
    while queue:
        level = deque()
        next_queue = []
        for node in queue:
            if left_to_right:
                level.append(node.val)      # add at the back
            else:
                level.appendleft(node.val)  # add at the front -> reversed order
            if node.left:
                next_queue.append(node.left)
            if node.right:
                next_queue.append(node.right)
        result.append(list(level))
        queue = next_queue
        left_to_right = not left_to_right   # flip direction for the next level
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    root = build_tree([3, 9, 20, None, None, 15, 7])        # expected [[3],[20,9],[15,7]]
    print("Brute  :", zigzag_brute(root))
    print("Optimal:", zigzag_optimal(root))

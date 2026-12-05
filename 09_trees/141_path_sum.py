"""
#141  Path Sum   [Easy | Must]
Category : Trees  ->  DFS Traversals & Properties
Link     : https://leetcode.com/problems/path-sum/
Problem  : Is there a root-to-leaf path whose values add up to targetSum?

How to run (open a terminal inside the "python" folder):
    python3 09_trees/141_path_sum.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (collect every root-to-leaf sum) ----------------
# Idea: walk the whole tree, record the sum of every root-to-leaf path in a list,
#       then check if targetSum is in that list.
# Time: O(n)   Space: O(n)
def has_path_sum_brute(root, target_sum):
    sums = []

    def walk(node, running):
        if node is None:
            return
        running += node.val
        if node.left is None and node.right is None:    # a leaf -> a full path ends here
            sums.append(running)
            return
        walk(node.left, running)
        walk(node.right, running)

    walk(root, 0)
    return target_sum in sums


# ---------------- Approach 2: Optimal (DFS subtracting from the target, stop early) ----------------
# Idea: at each node subtract its value from the target. At a leaf, the path works
#       if what is left equals the leaf's value. Return as soon as one path is found.
# Time: O(n) (stops early)   Space: O(h)
def has_path_sum_optimal(root, target_sum):
    if root is None:
        return False
    if root.left is None and root.right is None:
        return root.val == target_sum
    remaining = target_sum - root.val
    return has_path_sum_optimal(root.left, remaining) or has_path_sum_optimal(root.right, remaining)


# ---------------- Test ----------------
if __name__ == "__main__":
    root = build_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])
    for target in (22, 5):                  # expected True, False
        print("Brute  :", has_path_sum_brute(root, target))
        print("Optimal:", has_path_sum_optimal(root, target))

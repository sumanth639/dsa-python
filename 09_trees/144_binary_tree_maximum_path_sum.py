"""
#144  Binary Tree Maximum Path Sum   [Hard | Stretch]
Category : Trees  ->  DFS Traversals & Properties
Link     : https://leetcode.com/problems/binary-tree-maximum-path-sum/
Problem  : Find the maximum sum of any path in a binary tree (a path may start and end at any node).

How to run (open a terminal inside the "python" folder):
    python3 09_trees/144_binary_tree_maximum_path_sum.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force ----------------
# Idea: for EVERY node X, the best path that has X as its highest point is
#       X + best downward path on the left + best downward path on the right
#       (ignore a side if it is negative). Compute those downward paths from scratch each time.
# Time: O(n^2)   Space: O(h)
def max_path_sum_brute(root):
    def best_down(node):
        """Best sum of a path that starts at 'node' and only goes downward."""
        if node is None:
            return 0
        return node.val + max(0, best_down(node.left), best_down(node.right))

    def solve(node):
        if node is None:
            return float("-inf")
        through = node.val + max(0, best_down(node.left)) + max(0, best_down(node.right))
        return max(through, solve(node.left), solve(node.right))

    return solve(root)


# ---------------- Approach 2: Optimal (single DFS with a global best) ----------------
# Idea: the DFS returns "best downward path from this node" to its parent, and at the
#       same time updates the global best using the path that bends at this node.
# Time: O(n)   Space: O(h)
def max_path_sum_optimal(root):
    best = float("-inf")

    def gain(node):
        nonlocal best
        if node is None:
            return 0
        left = max(0, gain(node.left))      # ignore negative branches
        right = max(0, gain(node.right))
        best = max(best, node.val + left + right)   # path bending at this node
        return node.val + max(left, right)          # parent can only continue ONE side

    gain(root)
    return best


# ---------------- Test ----------------
if __name__ == "__main__":
    for arr in ([1, 2, 3], [-10, 9, 20, None, None, 15, 7]):    # expected 6, 42
        print("Brute  :", max_path_sum_brute(build_tree(arr)))
        print("Optimal:", max_path_sum_optimal(build_tree(arr)))

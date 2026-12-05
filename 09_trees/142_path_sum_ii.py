"""
#142  Path Sum II   [Medium | Should]
Category : Trees  ->  DFS Traversals & Properties
Link     : https://leetcode.com/problems/path-sum-ii/
Problem  : Return ALL root-to-leaf paths whose values add up to targetSum.

How to run (open a terminal inside the "python" folder):
    python3 09_trees/142_path_sum_ii.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (collect all paths, then filter) ----------------
# Idea: first list EVERY root-to-leaf path, then keep the ones whose sum matches.
# Time: O(n * h)   Space: O(n * h)
def path_sum_brute(root, target_sum):
    all_paths = []

    def walk(node, path):
        if node is None:
            return
        path = path + [node.val]            # makes a new list (copy) for every step
        if node.left is None and node.right is None:
            all_paths.append(path)
            return
        walk(node.left, path)
        walk(node.right, path)

    walk(root, [])
    return [path for path in all_paths if sum(path) == target_sum]


# ---------------- Approach 2: Optimal (Backtracking with remaining sum) ----------------
# Idea: keep ONE shared path list. Add a node, recurse, then remove it (backtrack).
#       At a leaf with remaining == 0, save a copy of the path.
# Time: O(n * h) worst case   Space: O(h) extra
def path_sum_optimal(root, target_sum):
    result = []
    path = []

    def backtrack(node, remaining):
        if node is None:
            return
        path.append(node.val)               # choose
        remaining -= node.val
        if node.left is None and node.right is None and remaining == 0:
            result.append(path[:])          # found a valid path (save a copy)
        backtrack(node.left, remaining)     # explore
        backtrack(node.right, remaining)
        path.pop()                          # un-choose

    backtrack(root, target_sum)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    root = build_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1])
    # expected [[5,4,11,2], [5,8,4,5]]
    print("Brute  :", sorted(path_sum_brute(root, 22)))
    print("Optimal:", sorted(path_sum_optimal(root, 22)))

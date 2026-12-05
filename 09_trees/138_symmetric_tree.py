"""
#138  Symmetric Tree   [Easy | Must]
Category : Trees  ->  DFS Traversals & Properties
Link     : https://leetcode.com/problems/symmetric-tree/
Problem  : Is a binary tree a mirror image of itself (symmetric around its centre)?

How to run (open a terminal inside the "python" folder):
    python3 09_trees/138_symmetric_tree.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_tree

# ---------------- Approach 1: Brute Force (level by level palindrome check) ----------------
# Idea: for every level, write the values (with None for gaps) into a list. A symmetric
#       tree has a palindrome on EVERY level.
# Time: O(n)   Space: O(n)
def is_symmetric_brute(root):
    if root is None:
        return True
    level = [root]
    while level:
        values = [node.val if node else None for node in level]
        if values != values[::-1]:          # not a palindrome -> not symmetric
            return False
        next_level = []
        for node in level:
            if node:
                next_level.append(node.left)
                next_level.append(node.right)
        level = next_level
        if all(node is None for node in level):
            break
    return True


# ---------------- Approach 2: Optimal (Recursion on two mirrored nodes) ----------------
# Idea: two nodes mirror each other if their values match, the LEFT of one mirrors the
#       RIGHT of the other, and the RIGHT of one mirrors the LEFT of the other.
# Time: O(n)   Space: O(h)
def is_symmetric_optimal(root):
    def mirror(a, b):
        if a is None and b is None:
            return True
        if a is None or b is None or a.val != b.val:
            return False
        return mirror(a.left, b.right) and mirror(a.right, b.left)

    return root is None or mirror(root.left, root.right)


# ---------------- Test ----------------
if __name__ == "__main__":
    for arr in ([1, 2, 2, 3, 4, 4, 3], [1, 2, 2, None, 3, None, 3]):    # expected True, False
        print("Brute  :", is_symmetric_brute(build_tree(arr)))
        print("Optimal:", is_symmetric_optimal(build_tree(arr)))

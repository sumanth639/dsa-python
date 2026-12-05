"""
#157  Serialize and Deserialize Binary Tree   [Hard | Stretch]
Category : Trees  ->  Construction / LCA / Serialize
Link     : https://leetcode.com/problems/serialize-and-deserialize-binary-tree/
Problem  : Design an algorithm to serialize a binary tree to a string and deserialize it back.

How to run (open a terminal inside the "python" folder):
    python3 09_trees/157_serialize_and_deserialize_binary_tree.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import TreeNode, build_tree, tree_to_array

# ---------------- Approach 1: Brute Force (level-order / BFS format) ----------------
# Idea: write the tree level by level like the array form "1,2,3,null,null,4,5".
#       To read it back, rebuild level by level with a queue of parents waiting for children.
# Time: O(n)   Space: O(n)
class CodecBrute:
    def serialize(self, root):
        if root is None:
            return ""
        parts = []
        queue = [root]
        while queue:
            node = queue.pop(0)
            if node is None:
                parts.append("null")
            else:
                parts.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
        return ",".join(parts)

    def deserialize(self, data):
        if data == "":
            return None
        parts = data.split(",")
        root = TreeNode(int(parts[0]))
        queue = [root]
        i = 1
        while queue:
            node = queue.pop(0)
            if parts[i] != "null":          # left child
                node.left = TreeNode(int(parts[i]))
                queue.append(node.left)
            i += 1
            if parts[i] != "null":          # right child
                node.right = TreeNode(int(parts[i]))
                queue.append(node.right)
            i += 1
        return root


# ---------------- Approach 2: Optimal (preorder / DFS format) ----------------
# Idea: preorder (root, left, right) with "null" markers describes the tree uniquely.
#       Reading it back: take a value, build the left subtree, then the right subtree.
#       It is shorter to write and needs no queue.
# Time: O(n)   Space: O(n)
class CodecOptimal:
    def serialize(self, root):
        parts = []

        def dfs(node):
            if node is None:
                parts.append("null")
                return
            parts.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return ",".join(parts)

    def deserialize(self, data):
        values = iter(data.split(","))

        def build():
            value = next(values)
            if value == "null":
                return None
            node = TreeNode(int(value))
            node.left = build()
            node.right = build()
            return node

        return build()


# ---------------- Test ----------------
if __name__ == "__main__":
    arr = [1, 2, 3, None, None, 4, 5]       # the tree must survive a round trip
    for name, codec in (("Brute  ", CodecBrute()), ("Optimal", CodecOptimal())):
        text = codec.serialize(build_tree(arr))
        print(name + ":", tree_to_array(codec.deserialize(text)))     # expected [1, 2, 3, None, None, 4, 5]

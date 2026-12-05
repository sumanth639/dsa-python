"""
#98  Intersection of Two Linked Lists   [Easy | Must]
Category : Linked List  ->  Merge / Sort / Misc
Link     : https://leetcode.com/problems/intersection-of-two-linked-lists/
Problem  : Return the node where two linked lists intersect (or None).

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/098_intersection_of_two_linked_lists.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_list

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every node in list A, walk the whole of list B looking for the SAME node.
# Time: O(n * m)   Space: O(1)
def get_intersection_brute(head_a, head_b):
    node_a = head_a
    while node_a:
        node_b = head_b
        while node_b:
            if node_a is node_b:            # 'is' compares the node itself, not its value
                return node_a
            node_b = node_b.next
        node_a = node_a.next
    return None


# ---------------- Approach 2: Optimal (two pointers that switch lists) ----------------
# Idea: pointer A walks list A then list B; pointer B walks list B then list A.
#       Both walk the same total distance, so they meet at the intersection
#       (or both reach None together if there is no intersection).
# Time: O(n + m)   Space: O(1)
def get_intersection_optimal(head_a, head_b):
    a, b = head_a, head_b
    while a is not b:
        a = a.next if a else head_b         # after finishing A, continue on B
        b = b.next if b else head_a         # after finishing B, continue on A
    return a


# ---------------- Test ----------------
if __name__ == "__main__":
    common = build_list([8, 4, 5])          # shared tail
    a = build_list([4, 1])
    b = build_list([5, 6, 1])
    a.next.next = common                    # A: 4 -> 1 -> 8 -> 4 -> 5
    b.next.next.next = common               # B: 5 -> 6 -> 1 -> 8 -> 4 -> 5
    print("Brute  :", get_intersection_brute(a, b).val)         # expected 8
    print("Optimal:", get_intersection_optimal(a, b).val)

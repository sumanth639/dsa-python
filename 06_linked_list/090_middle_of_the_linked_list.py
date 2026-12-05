"""
#90  Middle of the Linked List   [Easy | Must]
Category : Linked List  ->  Fast & Slow Pointers
Link     : https://leetcode.com/problems/middle-of-the-linked-list/
Problem  : Return the middle node of a linked list (the second middle if there are two).

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/090_middle_of_the_linked_list.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_list, list_to_array

# ---------------- Approach 1: Brute Force ----------------
# Idea: first pass counts the nodes; second pass walks n // 2 steps.
# Time: O(n) (two passes)   Space: O(1)
def middle_node_brute(head):
    length = 0
    node = head
    while node:
        length += 1
        node = node.next
    node = head
    for _ in range(length // 2):
        node = node.next
    return node


# ---------------- Approach 2: Optimal (slow & fast pointers) ----------------
# Idea: slow moves 1 step, fast moves 2 steps. When fast reaches the end,
#       slow is exactly in the middle - only ONE pass.
# Time: O(n)   Space: O(1)
def middle_node_optimal(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


# ---------------- Test ----------------
if __name__ == "__main__":
    for arr in ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5, 6]):   # expected [3,4,5], [4,5,6]
        print("Brute  :", list_to_array(middle_node_brute(build_list(arr))))
        print("Optimal:", list_to_array(middle_node_optimal(build_list(arr))))

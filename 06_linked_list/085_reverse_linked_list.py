"""
#85  Reverse Linked List   [Easy | Must]
Category : Linked List  ->  Reversal
Link     : https://leetcode.com/problems/reverse-linked-list/
Problem  : Reverse a singly linked list and return the new head.

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/085_reverse_linked_list.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_list, list_to_array

# ---------------- Approach 1: Brute Force ----------------
# Idea: copy all values into a list, then overwrite the nodes with the values in reverse.
# Time: O(n)   Space: O(n)
def reverse_list_brute(head):
    values = []
    node = head
    while node:
        values.append(node.val)
        node = node.next
    node = head
    for value in reversed(values):          # write values back, last one first
        node.val = value
        node = node.next
    return head


# ---------------- Approach 2: Optimal (flip the arrows with 3 pointers) ----------------
# Idea: walk the list; at each node point its 'next' backwards to 'prev'.
# Time: O(n)   Space: O(1)
def reverse_list_optimal(head):
    prev = None
    current = head
    while current:
        next_node = current.next            # remember the rest of the list
        current.next = prev                 # flip the arrow
        prev = current                      # move prev forward
        current = next_node                 # move current forward
    return prev                             # prev is the new head


# ---------------- Test ----------------
if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5]                   # expected [5, 4, 3, 2, 1]
    print("Brute  :", list_to_array(reverse_list_brute(build_list(arr))))
    print("Optimal:", list_to_array(reverse_list_optimal(build_list(arr))))

"""
#88  Reverse Linked List II   [Medium | Must]
Category : Linked List  ->  Reversal
Link     : https://leetcode.com/problems/reverse-linked-list-ii/
Problem  : Reverse the nodes of a linked list from position left to position right (1-based).

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/088_reverse_linked_list_ii.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import ListNode, build_list, list_to_array

# ---------------- Approach 1: Brute Force ----------------
# Idea: copy values into a list, reverse the slice [left-1 : right], build a new list.
# Time: O(n)   Space: O(n)
def reverse_between_brute(head, left, right):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    values[left - 1:right] = values[left - 1:right][::-1]
    return build_list(values)


# ---------------- Approach 2: Optimal (in-place "head insertion") ----------------
# Idea: walk to the node just before 'left'. Then repeatedly take the node after the
#       segment's first node and move it to the front of the segment.
# Time: O(n)   Space: O(1)
def reverse_between_optimal(head, left, right):
    dummy = ListNode(0, head)
    before = dummy
    for _ in range(left - 1):               # stop at the node just before position 'left'
        before = before.next
    current = before.next                   # first node of the segment (will end up last)
    for _ in range(right - left):
        move = current.next                 # node to move to the front
        current.next = move.next            # cut it out
        move.next = before.next             # put it at the front of the segment
        before.next = move
    return dummy.next


# ---------------- Test ----------------
if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5]                   # expected [1, 4, 3, 2, 5]
    print("Brute  :", list_to_array(reverse_between_brute(build_list(arr), 2, 4)))
    print("Optimal:", list_to_array(reverse_between_optimal(build_list(arr), 2, 4)))

"""
#97  Remove Duplicates from Sorted List   [Easy | Must]
Category : Linked List  ->  Merge / Sort / Misc
Link     : https://leetcode.com/problems/remove-duplicates-from-sorted-list/
Problem  : Delete duplicates from a sorted linked list so each value appears once.

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/097_remove_duplicates_from_sorted_list.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_list, list_to_array

# ---------------- Approach 1: Brute Force ----------------
# Idea: collect the values, remove duplicates (keeping order), build a new list.
# Time: O(n)   Space: O(n)
def delete_duplicates_brute(head):
    values = []
    while head:
        if not values or values[-1] != head.val:    # list is sorted, so compare with the last kept
            values.append(head.val)
        head = head.next
    return build_list(values)


# ---------------- Approach 2: Optimal (skip nodes in place) ----------------
# Idea: if the next node has the same value, bypass it (current.next = current.next.next).
#       Otherwise just move forward.
# Time: O(n)   Space: O(1)
def delete_duplicates_optimal(head):
    current = head
    while current and current.next:
        if current.val == current.next.val:
            current.next = current.next.next        # skip the duplicate
        else:
            current = current.next
    return head


# ---------------- Test ----------------
if __name__ == "__main__":
    arr = [1, 1, 2, 3, 3]                   # expected [1, 2, 3]
    print("Brute  :", list_to_array(delete_duplicates_brute(build_list(arr))))
    print("Optimal:", list_to_array(delete_duplicates_optimal(build_list(arr))))

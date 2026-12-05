"""
#93  Remove Nth Node From End of List   [Medium | Must]
Category : Linked List  ->  Fast & Slow Pointers
Link     : https://leetcode.com/problems/remove-nth-node-from-end-of-list/
Problem  : Remove the nth node from the END of the list and return the head.

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/093_remove_nth_node_from_end_of_list.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import ListNode, build_list, list_to_array

# ---------------- Approach 1: Brute Force ----------------
# Idea: pass 1 counts the length. The node to delete is at position (length - n) from the start.
#       Pass 2 walks there and deletes it.
# Time: O(n) (two passes)   Space: O(1)
def remove_nth_brute(head, n):
    length = 0
    node = head
    while node:
        length += 1
        node = node.next
    dummy = ListNode(0, head)
    prev = dummy
    for _ in range(length - n):             # stop at the node BEFORE the one to delete
        prev = prev.next
    prev.next = prev.next.next
    return dummy.next


# ---------------- Approach 2: Optimal (two pointers with a gap, one pass) ----------------
# Idea: move 'fast' n steps ahead. Then move both until fast reaches the end.
#       'slow' is then right before the node to delete.
# Time: O(n)   Space: O(1)
def remove_nth_optimal(head, n):
    dummy = ListNode(0, head)               # dummy handles "delete the head" case
    slow = fast = dummy
    for _ in range(n):
        fast = fast.next
    while fast.next:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next              # skip the target node
    return dummy.next


# ---------------- Test ----------------
if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5]                   # n=2 -> [1,2,3,5]
    print("Brute  :", list_to_array(remove_nth_brute(build_list(arr), 2)))
    print("Optimal:", list_to_array(remove_nth_optimal(build_list(arr), 2)))

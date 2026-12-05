"""
#87  Swap Nodes in Pairs   [Medium | Should]
Category : Linked List  ->  Reversal
Link     : https://leetcode.com/problems/swap-nodes-in-pairs/
Problem  : Swap every two adjacent nodes of a linked list (change links, not just values).

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/087_swap_nodes_in_pairs.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import ListNode, build_list, list_to_array

# ---------------- Approach 1: Brute Force ----------------
# Idea: copy the values to a list, swap neighbours there, build a brand new linked list.
# Time: O(n)   Space: O(n)
def swap_pairs_brute(head):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    for i in range(0, len(values) - 1, 2):
        values[i], values[i + 1] = values[i + 1], values[i]
    return build_list(values)


# ---------------- Approach 2: Optimal (re-link nodes with a dummy head) ----------------
# Idea: for each pair (first, second) rewire:  prev -> second -> first -> rest.
#       A dummy node in front means the head needs no special case.
# Time: O(n)   Space: O(1)
def swap_pairs_optimal(head):
    dummy = ListNode(0, head)
    prev = dummy
    while prev.next and prev.next.next:
        first = prev.next
        second = prev.next.next
        first.next = second.next            # first now points past the pair
        second.next = first                 # second points back to first
        prev.next = second                  # previous part points to second
        prev = first                        # move to the end of the swapped pair
    return dummy.next


# ---------------- Test ----------------
if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5]                   # expected [2, 1, 4, 3, 5]
    print("Brute  :", list_to_array(swap_pairs_brute(build_list(arr))))
    print("Optimal:", list_to_array(swap_pairs_optimal(build_list(arr))))

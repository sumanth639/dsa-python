"""
#94  Reorder List   [Medium | Must]
Category : Linked List  ->  Fast & Slow Pointers
Link     : https://leetcode.com/problems/reorder-list/
Problem  : Reorder L0 -> L1 -> ... -> Ln into L0 -> Ln -> L1 -> Ln-1 -> L2 -> ... (in-place).

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/094_reorder_list.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_list, list_to_array

# ---------------- Approach 1: Brute Force ----------------
# Idea: put all NODES in a list, then link them alternately from the front and the back.
# Time: O(n)   Space: O(n)
def reorder_list_brute(head):
    nodes = []
    node = head
    while node:
        nodes.append(node)
        node = node.next
    left, right = 0, len(nodes) - 1
    while left < right:
        nodes[left].next = nodes[right]     # front -> back
        left += 1
        if left == right:
            break
        nodes[right].next = nodes[left]     # back -> next front
        right -= 1
    nodes[left].next = None                 # end of the new list
    return head


# ---------------- Approach 2: Optimal (middle + reverse + merge) ----------------
# Idea: 1) find the middle  2) reverse the second half  3) merge the two halves by
#       taking one node from each, alternately.
# Time: O(n)   Space: O(1)
def reorder_list_optimal(head):
    if not head or not head.next:
        return head
    slow, fast = head, head
    while fast.next and fast.next.next:     # 1) find the middle
        slow = slow.next
        fast = fast.next.next
    second = slow.next
    slow.next = None                        # cut the list into two halves
    prev = None
    while second:                           # 2) reverse the second half
        next_node = second.next
        second.next = prev
        prev = second
        second = next_node
    first, second = head, prev
    while second:                           # 3) merge alternately
        first_next, second_next = first.next, second.next
        first.next = second
        second.next = first_next
        first, second = first_next, second_next
    return head


# ---------------- Test ----------------
if __name__ == "__main__":
    for arr in ([1, 2, 3, 4], [1, 2, 3, 4, 5]):     # expected [1,4,2,3], [1,5,2,4,3]
        print("Brute  :", list_to_array(reorder_list_brute(build_list(arr))))
        print("Optimal:", list_to_array(reorder_list_optimal(build_list(arr))))

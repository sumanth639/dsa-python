"""
#92  Linked List Cycle II   [Medium | Must]
Category : Linked List  ->  Fast & Slow Pointers
Link     : https://leetcode.com/problems/linked-list-cycle-ii/
Problem  : Return the node where the cycle begins (or None if there is no cycle).

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/092_linked_list_cycle_ii.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_list

# ---------------- Approach 1: Brute Force ----------------
# Idea: store visited nodes in a set. The first node we see TWICE is the cycle start.
# Time: O(n)   Space: O(n)
def detect_cycle_brute(head):
    visited = set()
    node = head
    while node:
        if node in visited:
            return node
        visited.add(node)
        node = node.next
    return None


# ---------------- Approach 2: Optimal (Floyd's algorithm, phase 2) ----------------
# Idea: 1) slow/fast pointers meet somewhere inside the cycle.
#       2) put one pointer back at head; move both ONE step at a time.
#          They meet exactly at the cycle start (distance maths works out).
# Time: O(n)   Space: O(1)
def detect_cycle_optimal(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:                    # phase 1: they met inside the cycle
            finder = head
            while finder is not slow:       # phase 2: walk together
                finder = finder.next
                slow = slow.next
            return finder
    return None


# ---------------- Test ----------------
if __name__ == "__main__":
    head = build_list([3, 2, 0, -4])
    tail = head
    while tail.next:
        tail = tail.next
    tail.next = head.next                   # cycle starts at the node with value 2
    print("Brute  :", detect_cycle_brute(head).val)         # expected 2
    print("Optimal:", detect_cycle_optimal(head).val)
    print("Brute  :", detect_cycle_brute(build_list([1, 2])))     # expected None
    print("Optimal:", detect_cycle_optimal(build_list([1, 2])))

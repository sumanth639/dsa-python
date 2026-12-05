"""
#91  Linked List Cycle   [Easy | Must]
Category : Linked List  ->  Fast & Slow Pointers
Link     : https://leetcode.com/problems/linked-list-cycle/
Problem  : Detect whether a linked list contains a cycle.

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/091_linked_list_cycle.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_list

# ---------------- Approach 1: Brute Force ----------------
# Idea: remember every node we have visited in a set. Seeing one again = cycle.
# Time: O(n)   Space: O(n)
def has_cycle_brute(head):
    visited = set()
    node = head
    while node:
        if node in visited:
            return True
        visited.add(node)
        node = node.next
    return False


# ---------------- Approach 2: Optimal (Floyd's Tortoise and Hare) ----------------
# Idea: slow moves 1 step, fast moves 2. If there is a cycle the fast one laps the
#       slow one and they meet. If fast hits the end there is no cycle.
# Time: O(n)   Space: O(1)
def has_cycle_optimal(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


# ---------------- Test ----------------
if __name__ == "__main__":
    head = build_list([3, 2, 0, -4])
    print("Brute  :", has_cycle_brute(head))        # expected False (no cycle yet)
    print("Optimal:", has_cycle_optimal(head))
    tail = head
    while tail.next:
        tail = tail.next
    tail.next = head.next                           # make the last node point back to node "2"
    print("Brute  :", has_cycle_brute(head))        # expected True
    print("Optimal:", has_cycle_optimal(head))

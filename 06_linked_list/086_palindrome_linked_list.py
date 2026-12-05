"""
#86  Palindrome Linked List   [Easy | Must]
Category : Linked List  ->  Reversal
Link     : https://leetcode.com/problems/palindrome-linked-list/
Problem  : Is the linked list a palindrome?

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/086_palindrome_linked_list.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import build_list

# ---------------- Approach 1: Brute Force ----------------
# Idea: copy the values into a list and compare it with its reverse.
# Time: O(n)   Space: O(n)
def is_palindrome_list_brute(head):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values == values[::-1]


# ---------------- Approach 2: Optimal (reverse the second half) ----------------
# Idea: 1) find the middle with slow/fast pointers
#       2) reverse the second half in place
#       3) compare the first half with the reversed second half
# Time: O(n)   Space: O(1)
def is_palindrome_list_optimal(head):
    slow = fast = head
    while fast and fast.next:               # slow ends at the middle
        slow = slow.next
        fast = fast.next.next

    prev = None                             # reverse from the middle onward
    while slow:
        next_node = slow.next
        slow.next = prev
        prev = slow
        slow = next_node

    left, right = head, prev                # compare both halves
    while right:
        if left.val != right.val:
            return False
        left = left.next
        right = right.next
    return True


# ---------------- Test ----------------
if __name__ == "__main__":
    for arr in ([1, 2, 2, 1], [1, 2]):      # expected True, False
        print("Brute  :", is_palindrome_list_brute(build_list(arr)))
        print("Optimal:", is_palindrome_list_optimal(build_list(arr)))

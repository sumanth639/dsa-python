"""
#100  Sort List   [Medium | Must]
Category : Linked List  ->  Merge / Sort / Misc
Link     : https://leetcode.com/problems/sort-list/
Problem  : Sort a linked list in ascending order (aim for O(n log n)).

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/100_sort_list.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import ListNode, build_list, list_to_array

# ---------------- Approach 1: Brute Force ----------------
# Idea: copy the values into a list, sort the list, write the values back into the nodes.
# Time: O(n log n)   Space: O(n)
def sort_list_brute(head):
    values = []
    node = head
    while node:
        values.append(node.val)
        node = node.next
    values.sort()
    node = head
    for value in values:
        node.val = value
        node = node.next
    return head


# ---------------- Approach 2: Optimal (Merge Sort on the linked list) ----------------
# Idea: split the list in half (slow/fast pointers), sort each half recursively,
#       then merge the two sorted halves. No extra array needed.
# Time: O(n log n)   Space: O(log n) recursion
def merge_sorted(a, b):
    dummy = ListNode(0)
    tail = dummy
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a if a else b
    return dummy.next


def sort_list_optimal(head):
    if not head or not head.next:           # 0 or 1 node is already sorted
        return head
    slow, fast = head, head.next            # find the middle (slow ends at the end of 1st half)
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    second = slow.next
    slow.next = None                        # cut the list in two
    return merge_sorted(sort_list_optimal(head), sort_list_optimal(second))


# ---------------- Test ----------------
if __name__ == "__main__":
    arr = [4, 2, 1, 3]                      # expected [1, 2, 3, 4]
    print("Brute  :", list_to_array(sort_list_brute(build_list(arr))))
    print("Optimal:", list_to_array(sort_list_optimal(build_list(arr))))

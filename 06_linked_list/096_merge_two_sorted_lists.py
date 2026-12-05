"""
#96  Merge Two Sorted Lists   [Easy | Must]
Category : Linked List  ->  Merge / Sort / Misc
Link     : https://leetcode.com/problems/merge-two-sorted-lists/
Problem  : Merge two sorted linked lists into one sorted list.

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/096_merge_two_sorted_lists.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import ListNode, build_list, list_to_array

# ---------------- Approach 1: Brute Force ----------------
# Idea: dump all values from both lists into one Python list, sort it, build a new list.
# Time: O((n+m) log(n+m))   Space: O(n+m)
def merge_two_lists_brute(list1, list2):
    values = []
    for head in (list1, list2):
        while head:
            values.append(head.val)
            head = head.next
    values.sort()
    return build_list(values)


# ---------------- Approach 2: Optimal (dummy node + two pointers) ----------------
# Idea: compare the front nodes of both lists, attach the smaller one to the result
#       and move that list forward. When one list ends, attach the rest of the other.
# Time: O(n+m)   Space: O(1)
def merge_two_lists_optimal(list1, list2):
    dummy = ListNode(0)                     # starting point so we never special-case the head
    tail = dummy
    while list1 and list2:
        if list1.val <= list2.val:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next
        tail = tail.next
    tail.next = list1 if list1 else list2   # one list may still have nodes left
    return dummy.next


# ---------------- Test ----------------
if __name__ == "__main__":
    a, b = [1, 2, 4], [1, 3, 4]             # expected [1, 1, 2, 3, 4, 4]
    print("Brute  :", list_to_array(merge_two_lists_brute(build_list(a), build_list(b))))
    print("Optimal:", list_to_array(merge_two_lists_optimal(build_list(a), build_list(b))))

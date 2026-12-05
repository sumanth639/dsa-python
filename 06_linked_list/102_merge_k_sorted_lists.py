"""
#102  Merge k Sorted Lists   [Hard | Stretch]
Category : Linked List  ->  Merge / Sort / Misc
Link     : https://leetcode.com/problems/merge-k-sorted-lists/
Problem  : Merge k sorted linked lists into one sorted list.

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/102_merge_k_sorted_lists.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import ListNode, build_list, list_to_array

# ---------------- Approach 1: Brute Force ----------------
# Idea: put every value from every list into one big list, sort it, build a new linked list.
# Time: O(N log N) where N = total nodes   Space: O(N)
def merge_k_lists_brute(lists):
    values = []
    for head in lists:
        while head:
            values.append(head.val)
            head = head.next
    values.sort()
    return build_list(values)


# ---------------- Approach 2: Optimal (Divide and Conquer - merge in pairs) ----------------
# Idea: merge list 0 with list 1, list 2 with list 3, ... Repeat on the results until
#       one list is left. Like a tournament: only log k rounds, each touching N nodes.
# Time: O(N log k)   Space: O(1) extra
def merge_two(a, b):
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


def merge_k_lists_optimal(lists):
    if not lists:
        return None
    while len(lists) > 1:
        merged = []
        for i in range(0, len(lists), 2):
            second = lists[i + 1] if i + 1 < len(lists) else None
            merged.append(merge_two(lists[i], second))
        lists = merged
    return lists[0]


# ---------------- Test ----------------
if __name__ == "__main__":
    data = [[1, 4, 5], [1, 3, 4], [2, 6]]   # expected [1,1,2,3,4,4,5,6]
    print("Brute  :", list_to_array(merge_k_lists_brute([build_list(x) for x in data])))
    print("Optimal:", list_to_array(merge_k_lists_optimal([build_list(x) for x in data])))

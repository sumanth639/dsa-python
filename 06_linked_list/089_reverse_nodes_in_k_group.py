"""
#89  Reverse Nodes in k-Group   [Hard | Stretch]
Category : Linked List  ->  Reversal
Link     : https://leetcode.com/problems/reverse-nodes-in-k-group/
Problem  : Reverse the list in groups of k nodes (leave a final short group as it is).

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/089_reverse_nodes_in_k_group.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import ListNode, build_list, list_to_array

# ---------------- Approach 1: Brute Force ----------------
# Idea: copy values to a list, reverse every full chunk of k, build a new list.
# Time: O(n)   Space: O(n)
def reverse_k_group_brute(head, k):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    for start in range(0, len(values) - k + 1, k):          # only FULL chunks
        values[start:start + k] = values[start:start + k][::-1]
    return build_list(values)


# ---------------- Approach 2: Optimal (reverse group by group in-place) ----------------
# Idea: for each group: check that k nodes exist, reverse those k nodes with the
#       3-pointer method, and stitch the group back between its neighbours.
# Time: O(n)   Space: O(1)
def reverse_k_group_optimal(head, k):
    dummy = ListNode(0, head)
    group_prev = dummy                      # node just before the current group
    while True:
        kth = group_prev                    # find the k-th node of this group
        for _ in range(k):
            kth = kth.next
            if not kth:
                return dummy.next           # fewer than k nodes left -> done
        group_next = kth.next               # first node of the next group

        prev, current = group_next, group_prev.next
        while current != group_next:        # reverse the k nodes
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        old_first = group_prev.next         # the old first node is now the group's last
        group_prev.next = kth               # connect previous part to the new first (kth)
        group_prev = old_first              # next group starts after the old first node


# ---------------- Test ----------------
if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5]                   # k=2 -> [2,1,4,3,5]   k=3 -> [3,2,1,4,5]
    for k in (2, 3):
        print("Brute  :", list_to_array(reverse_k_group_brute(build_list(arr), k)))
        print("Optimal:", list_to_array(reverse_k_group_optimal(build_list(arr), k)))

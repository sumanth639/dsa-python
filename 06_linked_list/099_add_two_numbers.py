"""
#99  Add Two Numbers   [Medium | Must]
Category : Linked List  ->  Merge / Sort / Misc
Link     : https://leetcode.com/problems/add-two-numbers/
Problem  : Two numbers are stored as linked lists with digits in REVERSE order. Return their sum as a list.

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/099_add_two_numbers.py
"""

import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from helpers import ListNode, build_list, list_to_array

# ---------------- Approach 1: Brute Force ----------------
# Idea: turn each list into a real integer, add them, then turn the result back into a list.
#       (Fine in Python because integers can be any size.)
# Time: O(n + m)   Space: O(n + m)
def add_two_numbers_brute(l1, l2):
    def to_number(head):
        digits = []
        while head:
            digits.append(str(head.val))
            head = head.next
        return int("".join(reversed(digits)))       # digits are stored backwards

    total = to_number(l1) + to_number(l2)
    return build_list([int(d) for d in reversed(str(total))])


# ---------------- Approach 2: Optimal (digit by digit with carry) ----------------
# Idea: both lists start with the ones digit, exactly how school addition starts.
#       Add digit + digit + carry, write (sum % 10), carry (sum // 10).
# Time: O(max(n, m))   Space: O(1) extra (output list not counted)
def add_two_numbers_optimal(l1, l2):
    dummy = ListNode(0)
    tail = dummy
    carry = 0
    while l1 or l2 or carry:
        total = carry
        if l1:
            total += l1.val
            l1 = l1.next
        if l2:
            total += l2.val
            l2 = l2.next
        tail.next = ListNode(total % 10)
        tail = tail.next
        carry = total // 10
    return dummy.next


# ---------------- Test ----------------
if __name__ == "__main__":
    a, b = [2, 4, 3], [5, 6, 4]             # 342 + 465 = 807 -> expected [7, 0, 8]
    print("Brute  :", list_to_array(add_two_numbers_brute(build_list(a), build_list(b))))
    print("Optimal:", list_to_array(add_two_numbers_optimal(build_list(a), build_list(b))))

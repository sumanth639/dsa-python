"""
#113  Remove K Digits   [Medium | Should]
Category : Stack & Queue  ->  Monotonic Stack
Link     : https://leetcode.com/problems/remove-k-digits/
Problem  : Remove k digits from a number string so the remaining number is the smallest possible.

How to run (open a terminal inside the "python" folder):
    python3 07_stack_and_queue/113_remove_k_digits.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: do k rounds. In each round try deleting EVERY digit and keep the smallest
#       resulting string (same length, so normal string comparison works).
# Time: O(k * n^2)   Space: O(n)
def remove_k_digits_brute(num, k):
    for _ in range(k):
        if num == "":
            break
        best = None
        for i in range(len(num)):
            candidate = num[:i] + num[i + 1:]
            if best is None or candidate < best:
                best = candidate
        num = best
    num = num.lstrip("0")                   # no leading zeros
    return num if num else "0"


# ---------------- Approach 2: Optimal (Monotonic increasing Stack) ----------------
# Idea: a digit bigger than the NEXT digit should be removed (it makes the number bigger).
#       Keep a stack of increasing digits; pop bigger digits while we still may remove some.
# Time: O(n)   Space: O(n)
def remove_k_digits_optimal(num, k):
    stack = []
    for digit in num:
        while k > 0 and stack and stack[-1] > digit:
            stack.pop()                     # remove the larger earlier digit
            k -= 1
        stack.append(digit)
    if k > 0:                               # still need to remove: take them from the end
        stack = stack[:-k]
    result = "".join(stack).lstrip("0")
    return result if result else "0"


# ---------------- Test ----------------
if __name__ == "__main__":
    for num, k in (("1432219", 3), ("10200", 1), ("10", 2)):    # expected "1219", "200", "0"
        print("Brute  :", remove_k_digits_brute(num, k))
        print("Optimal:", remove_k_digits_optimal(num, k))

"""
#230  Sum of Two Integers   [Medium | Should]
Category : Bit Manipulation  ->  Bit Tricks
Link     : https://leetcode.com/problems/sum-of-two-integers/
Problem  : Add two integers WITHOUT using the + or - operators.

How to run (open a terminal inside the "python" folder):
    python3 05_bit_manipulation/230_sum_of_two_integers.py
"""

# ---------------- Approach 1: Brute Force (count up / down one by one) ----------------
# Idea: add b to a by stepping a up (or down) by 1, b times. Fine for small numbers.
#       (It uses +=1 as "increment"; the real challenge is the bitwise solution below.)
# Time: O(|b|)   Space: O(1)
def get_sum_brute(a, b):
    step = 1 if b > 0 else -1
    for _ in range(abs(b)):
        a += step
    return a


# ---------------- Approach 2: Optimal (bitwise add with carry) ----------------
# Idea: a ^ b adds the bits WITHOUT carry. (a & b) << 1 is the carry. Repeat until the
#       carry is 0. Python integers are unlimited, so we mask to 32 bits to emulate a
#       32-bit signed integer (and convert back if the sign bit is set).
# Time: O(32)   Space: O(1)
def get_sum_optimal(a, b):
    mask = 0xFFFFFFFF                       # keep only 32 bits
    while b & mask:                         # while there is still a carry
        carry = ((a & b) << 1) & mask
        a = (a ^ b) & mask
        b = carry
    # if the 32-bit result has the sign bit set it is negative
    return a if a <= 0x7FFFFFFF else ~(a ^ mask)


# ---------------- Test ----------------
if __name__ == "__main__":
    for a, b in ((1, 2), (2, 3), (-2, 3), (5, -7)):     # expected 3, 5, 1, -2
        print("Brute  :", get_sum_brute(a, b))
        print("Optimal:", get_sum_optimal(a, b))

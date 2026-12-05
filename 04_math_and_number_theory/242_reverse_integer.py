"""
#242  Reverse Integer   [Medium | Should]
Category : Math & Number Theory  ->  Number Basics / Primes / Power
Link     : https://leetcode.com/problems/reverse-integer/
Problem  : Reverse the digits of a 32-bit signed integer; return 0 if the result overflows.

How to run (open a terminal inside the "python" folder):
    python3 04_math_and_number_theory/242_reverse_integer.py
"""

# ---------------- Approach 1: Brute Force (use string reversal) ----------------
# Idea: reverse the digits as text, put the sign back, and check the 32-bit range.
# Time: O(d)   Space: O(d)
def reverse_integer_brute(x):
    sign = -1 if x < 0 else 1
    reversed_number = sign * int(str(abs(x))[::-1])
    if reversed_number < -2 ** 31 or reversed_number > 2 ** 31 - 1:
        return 0
    return reversed_number


# ---------------- Approach 2: Optimal (pop and push digits with maths) ----------------
# Idea: repeatedly take the last digit (x % 10) and append it to the result
#       (result * 10 + digit). Check for overflow before it can happen.
# Time: O(d)   Space: O(1)
def reverse_integer_optimal(x):
    INT_MAX, INT_MIN = 2 ** 31 - 1, -2 ** 31
    sign = -1 if x < 0 else 1
    x = abs(x)
    result = 0
    while x:
        digit = x % 10
        x //= 10
        if result > (INT_MAX - digit) // 10:        # result * 10 + digit would overflow
            return 0
        result = result * 10 + digit
    result *= sign
    return result if INT_MIN <= result <= INT_MAX else 0


# ---------------- Test ----------------
if __name__ == "__main__":
    for x in (123, -123, 120, 1534236469):  # expected 321, -321, 21, 0
        print("Brute  :", reverse_integer_brute(x))
        print("Optimal:", reverse_integer_optimal(x))

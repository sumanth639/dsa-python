"""
#237  Palindrome Number   [Easy | Must]
Category : Math & Number Theory  ->  Number Basics / Primes / Power
Link     : https://leetcode.com/problems/palindrome-number/
Problem  : Is an integer a palindrome (reads the same forwards and backwards)?

How to run (open a terminal inside the "python" folder):
    python3 04_math_and_number_theory/237_palindrome_number.py
"""

# ---------------- Approach 1: Brute Force (convert to a string) ----------------
# Idea: turn the number into text and compare it with its reverse. Negative numbers
#       have a '-' in front, so they can never be palindromes.
# Time: O(d) (d = digits)   Space: O(d)
def is_palindrome_number_brute(x):
    text = str(x)
    return text == text[::-1]


# ---------------- Approach 2: Optimal (reverse only HALF of the number, no string) ----------------
# Idea: build the reversed second half digit by digit. When the reversed part is >= the
#       remaining first half we have processed half the digits; compare the two halves.
# Time: O(d)   Space: O(1)
def is_palindrome_number_optimal(x):
    if x < 0 or (x % 10 == 0 and x != 0):   # negatives and numbers ending in 0 (except 0) can't be palindromes
        return False
    reversed_half = 0
    while x > reversed_half:
        reversed_half = reversed_half * 10 + x % 10     # move the last digit of x onto reversed_half
        x //= 10
    # even digits: x == reversed_half;  odd digits: the middle digit sits in reversed_half
    return x == reversed_half or x == reversed_half // 10


# ---------------- Test ----------------
if __name__ == "__main__":
    for x in (121, -121, 10, 12321, 0):     # expected True, False, False, True, True
        print("Brute  :", is_palindrome_number_brute(x))
        print("Optimal:", is_palindrome_number_optimal(x))

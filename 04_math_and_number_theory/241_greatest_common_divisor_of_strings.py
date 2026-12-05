"""
#241  Greatest Common Divisor of Strings   [Easy | Must]
Category : Math & Number Theory  ->  Number Basics / Primes / Power
Link     : https://leetcode.com/problems/greatest-common-divisor-of-strings/
Problem  : Return the largest string x such that x divides both str1 and str2 (both are made of x repeated), or "".

How to run (open a terminal inside the "python" folder):
    python3 04_math_and_number_theory/241_greatest_common_divisor_of_strings.py
"""

# ---------------- Approach 1: Brute Force (try every prefix length) ----------------
# Idea: a common divisor string must be a PREFIX of both. Try prefix lengths from the
#       shortest string's length down to 1; the first one that repeats to build both works.
# Time: O(min(m,n) * (m + n))   Space: O(m + n)
def gcd_of_strings_brute(str1, str2):
    for length in range(min(len(str1), len(str2)), 0, -1):
        if len(str1) % length == 0 and len(str2) % length == 0:
            candidate = str1[:length]
            if candidate * (len(str1) // length) == str1 and candidate * (len(str2) // length) == str2:
                return candidate
    return ""


# ---------------- Approach 2: Optimal (check the concatenations, then use the number GCD) ----------------
# Idea: a common divisor string exists only if str1 + str2 == str2 + str1. Its length is then
#       gcd(len(str1), len(str2)), and it is simply that many characters of str1.
# Time: O(m + n)   Space: O(m + n)
from math import gcd


def gcd_of_strings_optimal(str1, str2):
    if str1 + str2 != str2 + str1:
        return ""
    return str1[:gcd(len(str1), len(str2))]


# ---------------- Test ----------------
if __name__ == "__main__":
    for a, b in (("ABCABC", "ABC"), ("ABABAB", "ABAB"), ("LEET", "CODE")):  # expected ABC, AB, ""
        print("Brute  :", repr(gcd_of_strings_brute(a, b)))
        print("Optimal:", repr(gcd_of_strings_optimal(a, b)))

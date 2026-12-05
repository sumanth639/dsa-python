"""
#240  Sqrt(x)   [Easy | Must]
Category : Math & Number Theory  ->  Number Basics / Primes / Power
Link     : https://leetcode.com/problems/sqrtx/
Problem  : Return the integer square root of x (rounded down) without using a built-in sqrt.

How to run (open a terminal inside the "python" folder):
    python3 04_math_and_number_theory/240_sqrt_x.py
"""

# ---------------- Approach 1: Brute Force (try 0, 1, 2, ...) ----------------
# Idea: keep increasing i until i * i goes above x. The answer is the last i that worked.
# Time: O(sqrt(x))   Space: O(1)
def my_sqrt_brute(x):
    i = 0
    while (i + 1) * (i + 1) <= x:
        i += 1
    return i


# ---------------- Approach 2: Optimal (Binary Search on the answer) ----------------
# Idea: the answer is between 0 and x. Look at the middle: if mid*mid is too big go left,
#       otherwise remember mid and go right.
# Time: O(log x)   Space: O(1)
def my_sqrt_optimal(x):
    low, high = 0, x
    answer = 0
    while low <= high:
        mid = (low + high) // 2
        if mid * mid <= x:
            answer = mid                    # mid is a valid candidate - try a bigger one
            low = mid + 1
        else:
            high = mid - 1
    return answer


# ---------------- Test ----------------
if __name__ == "__main__":
    for x in (4, 8, 0, 2147395599):         # expected 2, 2, 0, 46339
        print("Brute  :", my_sqrt_brute(x) if x < 10**6 else my_sqrt_optimal(x))
        print("Optimal:", my_sqrt_optimal(x))

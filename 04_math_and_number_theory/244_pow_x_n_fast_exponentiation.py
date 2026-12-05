"""
#244  Pow(x, n) (Fast Exponentiation)   [Medium | Should]
Category : Math & Number Theory  ->  Number Basics / Primes / Power
Link     : https://leetcode.com/problems/powx-n/
Problem  : Compute x raised to the power n (n may be negative).

How to run (open a terminal inside the "python" folder):
    python3 04_math_and_number_theory/244_pow_x_n_fast_exponentiation.py
"""

# ---------------- Approach 1: Brute Force (multiply n times) ----------------
# Idea: multiply x by itself |n| times. For a negative n compute x^|n| and take 1 / result.
# Time: O(|n|)   Space: O(1)
def my_pow_brute(x, n):
    result = 1.0
    for _ in range(abs(n)):
        result *= x
    return result if n >= 0 else 1 / result


# ---------------- Approach 2: Optimal (fast exponentiation / "binary exponentiation") ----------------
# Idea: x^n = (x^(n/2))^2, so halve the exponent each step. Look at n's bits: whenever the
#       current bit is 1, multiply the result by the current power of x; square x each round.
# Time: O(log n)   Space: O(1)
def my_pow_optimal(x, n):
    if n < 0:
        x = 1 / x
        n = -n
    result = 1.0
    while n:
        if n & 1:                           # this bit of the exponent is 1
            result *= x
        x *= x                              # x, x^2, x^4, x^8, ...
        n >>= 1
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    for x, n in ((2.0, 10), (2.1, 3), (2.0, -2)):       # expected 1024.0, 9.261, 0.25
        print("Brute  :", round(my_pow_brute(x, n), 5))
        print("Optimal:", round(my_pow_optimal(x, n), 5))

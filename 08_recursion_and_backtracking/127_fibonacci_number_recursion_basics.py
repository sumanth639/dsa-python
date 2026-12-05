"""
#127  Fibonacci Number (recursion basics)   [Easy | Must]
Category : Recursion & Backtracking  ->  Grid / Constraint Search
Link     : https://leetcode.com/problems/fibonacci-number/
Problem  : Return the nth Fibonacci number (F0 = 0, F1 = 1, F(n) = F(n-1) + F(n-2)).

How to run (open a terminal inside the "python" folder):
    python3 08_recursion_and_backtracking/127_fibonacci_number_recursion_basics.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: copy the definition directly. It recomputes the same values again and again.
# Time: O(2^n)   Space: O(n) recursion
def fib_brute(n):
    if n <= 1:                              # base cases: F0 = 0, F1 = 1
        return n
    return fib_brute(n - 1) + fib_brute(n - 2)


# ---------------- Approach 2: Optimal (iteration, keep only the last two values) ----------------
# Idea: build the sequence upwards, remembering just the previous two numbers.
# Time: O(n)   Space: O(1)
def fib_optimal(n):
    if n <= 1:
        return n
    prev, current = 0, 1                    # F0, F1
    for _ in range(2, n + 1):
        prev, current = current, prev + current
    return current


# ---------------- Test ----------------
if __name__ == "__main__":
    for n in (2, 10, 20):                   # expected 1, 55, 6765
        print("Brute  :", fib_brute(n))
        print("Optimal:", fib_optimal(n))

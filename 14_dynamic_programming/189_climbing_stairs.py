"""
#189  Climbing Stairs   [Easy | Must]
Category : Dynamic Programming  ->  1D / Fibonacci Style
Link     : https://leetcode.com/problems/climbing-stairs/
Problem  : You climb a staircase of n steps taking 1 or 2 steps at a time. In how many distinct ways can you reach the top?

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/189_climbing_stairs.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: the last move was either a 1-step (from n-1) or a 2-step (from n-2).
#       ways(n) = ways(n-1) + ways(n-2).  Same sub-problems get solved again and again.
# Time: O(2^n)   Space: O(n) recursion
def climb_stairs_brute(n):
    if n <= 2:                              # 1 step -> 1 way, 2 steps -> 2 ways
        return n
    return climb_stairs_brute(n - 1) + climb_stairs_brute(n - 2)


# ---------------- Approach 2: Optimal (bottom-up DP, two variables) ----------------
# Idea: build from small to large and only remember the last two answers.
# Time: O(n)   Space: O(1)
def climb_stairs_optimal(n):
    if n <= 2:
        return n
    prev, current = 1, 2                    # ways(1), ways(2)
    for _ in range(3, n + 1):
        prev, current = current, prev + current
    return current


# ---------------- Test ----------------
if __name__ == "__main__":
    for n in (2, 3, 10):                    # expected 2, 3, 89
        print("Brute  :", climb_stairs_brute(n))
        print("Optimal:", climb_stairs_optimal(n))

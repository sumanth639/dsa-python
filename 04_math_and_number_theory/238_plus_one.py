"""
#238  Plus One   [Easy | Must]
Category : Math & Number Theory  ->  Number Basics / Primes / Power
Link     : https://leetcode.com/problems/plus-one/
Problem  : A number is stored as an array of digits (most significant first). Add one to it.

How to run (open a terminal inside the "python" folder):
    python3 04_math_and_number_theory/238_plus_one.py
"""

# ---------------- Approach 1: Brute Force (convert to an integer and back) ----------------
# Idea: join the digits into a number, add 1, split it back into digits.
#       (Works in Python for any size; in many languages the number would overflow.)
# Time: O(n)   Space: O(n)
def plus_one_brute(digits):
    number = int("".join(str(d) for d in digits))
    return [int(ch) for ch in str(number + 1)]


# ---------------- Approach 2: Optimal (add from the right with carry) ----------------
# Idea: start at the last digit. If it is less than 9 just add 1 and stop. A 9 becomes 0
#       and the carry moves left. If every digit was 9 we need a new leading 1.
# Time: O(n)   Space: O(1) extra
def plus_one_optimal(digits):
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits                   # no carry left
        digits[i] = 0                       # 9 + 1 = 10 -> write 0, carry on
    return [1] + digits                     # all were 9s: 999 -> 1000


# ---------------- Test ----------------
if __name__ == "__main__":
    for digits in ([1, 2, 3], [4, 3, 2, 1], [9], [9, 9]):       # expected [1,2,4], [4,3,2,2], [1,0], [1,0,0]
        print("Brute  :", plus_one_brute(digits[:]))
        print("Optimal:", plus_one_optimal(digits[:]))

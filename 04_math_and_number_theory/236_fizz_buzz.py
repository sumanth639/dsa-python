"""
#236  Fizz Buzz   [Easy | Must]
Category : Math & Number Theory  ->  Number Basics / Primes / Power
Link     : https://leetcode.com/problems/fizz-buzz/
Problem  : For 1..n return "Fizz" if divisible by 3, "Buzz" if by 5, "FizzBuzz" if by both, otherwise the number as text.

How to run (open a terminal inside the "python" folder):
    python3 04_math_and_number_theory/236_fizz_buzz.py
"""

# ---------------- Approach 1: Brute Force (if / elif chain) ----------------
# Idea: check the "both" case FIRST (divisible by 15), then 3, then 5.
# Time: O(n)   Space: O(1) extra
def fizz_buzz_brute(n):
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result


# ---------------- Approach 2: Optimal (build the word by concatenation) ----------------
# Idea: start with an empty string, add "Fizz" if divisible by 3 and "Buzz" if divisible by 5.
#       If still empty use the number. Adding a new rule (e.g. 7 -> "Jazz") is just one more line.
# Time: O(n)   Space: O(1) extra
def fizz_buzz_optimal(n):
    result = []
    for i in range(1, n + 1):
        word = ""
        if i % 3 == 0:
            word += "Fizz"
        if i % 5 == 0:
            word += "Buzz"
        result.append(word or str(i))
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    n = 15                                  # expected [..., 'Fizz', '4', 'Buzz', ..., 'FizzBuzz']
    print("Brute  :", fizz_buzz_brute(n))
    print("Optimal:", fizz_buzz_optimal(n))

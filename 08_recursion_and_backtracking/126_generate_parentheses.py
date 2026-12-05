"""
#126  Generate Parentheses   [Medium | Must]
Category : Recursion & Backtracking  ->  Permutations / Generation
Link     : https://leetcode.com/problems/generate-parentheses/
Problem  : Generate all valid combinations of n pairs of parentheses.

How to run (open a terminal inside the "python" folder):
    python3 08_recursion_and_backtracking/126_generate_parentheses.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: build EVERY string of length 2n made of '(' and ')' (2^(2n) strings),
#       then keep only the valid ones.
# Time: O(2^(2n) * n)   Space: O(2^(2n) * n)
def generate_parenthesis_brute(n):
    result = []

    def is_valid(s):
        balance = 0
        for ch in s:
            balance += 1 if ch == "(" else -1
            if balance < 0:                 # a ')' came before its '('
                return False
        return balance == 0

    def build(current):
        if len(current) == 2 * n:
            if is_valid(current):
                result.append(current)
            return
        build(current + "(")
        build(current + ")")

    build("")
    return result


# ---------------- Approach 2: Optimal (Backtracking with open/close counts) ----------------
# Idea: only build valid strings. We may add '(' if fewer than n are open so far, and
#       we may add ')' only if there are more '(' than ')' (there is something to close).
# Time: O(4^n / sqrt(n))  (Catalan number)   Space: O(n)
def generate_parenthesis_optimal(n):
    result = []

    def backtrack(current, opened, closed):
        if len(current) == 2 * n:
            result.append(current)
            return
        if opened < n:                      # we may still open a bracket
            backtrack(current + "(", opened + 1, closed)
        if closed < opened:                 # we may close one that is open
            backtrack(current + ")", opened, closed + 1)

    backtrack("", 0, 0)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    n = 3                                   # expected ((())) (()()) (())() ()(()) ()()()
    print("Brute  :", sorted(generate_parenthesis_brute(n)))
    print("Optimal:", sorted(generate_parenthesis_optimal(n)))

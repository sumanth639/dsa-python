"""
#62  Repeated Substring Pattern   [Easy | Must]
Category : Strings  ->  Searching / Pattern Matching
Link     : https://leetcode.com/problems/repeated-substring-pattern/
Problem  : Can the string be built by repeating one of its substrings two or more times?

How to run (open a terminal inside the "python" folder):
    python3 02_strings/062_repeated_substring_pattern.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every possible piece length that divides n, repeat the piece and compare.
# Time: O(n * number of divisors)   Space: O(n)
def repeated_substring_brute(s):
    n = len(s)
    for length in range(1, n // 2 + 1):
        if n % length == 0:                 # the piece must fit a whole number of times
            piece = s[:length]
            if piece * (n // length) == s:
                return True
    return False


# ---------------- Approach 2: Optimal (String doubling trick) ----------------
# Idea: if s is made of a repeated piece, then s appears inside (s + s) with the
#       first and last character removed. (A non-repeating s can only match at the ends.)
# Time: O(n)   Space: O(n)
def repeated_substring_optimal(s):
    return s in (s + s)[1:-1]


# ---------------- Test ----------------
if __name__ == "__main__":
    for s in ("abab", "aba", "abcabcabcabc"):       # expected True, False, True
        print("Brute  :", repeated_substring_brute(s))
        print("Optimal:", repeated_substring_optimal(s))

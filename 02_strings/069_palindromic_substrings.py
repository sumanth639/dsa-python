"""
#69  Palindromic Substrings   [Medium | Should]
Category : Strings  ->  Two Pointers
Link     : https://leetcode.com/problems/palindromic-substrings/
Problem  : Count how many substrings of s are palindromes.

How to run (open a terminal inside the "python" folder):
    python3 02_strings/069_palindromic_substrings.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: check every substring and count the palindromes.
# Time: O(n^3)   Space: O(1)
def count_substrings_brute(s):
    count = 0
    for start in range(len(s)):
        for end in range(start, len(s)):
            piece = s[start:end + 1]
            if piece == piece[::-1]:
                count += 1
    return count


# ---------------- Approach 2: Optimal (Expand Around Centre) ----------------
# Idea: expand from every centre. Each successful expansion step is one more palindrome.
# Time: O(n^2)   Space: O(1)
def count_substrings_optimal(s):
    def expand(left, right):
        found = 0
        while left >= 0 and right < len(s) and s[left] == s[right]:
            found += 1                      # s[left..right] is a palindrome
            left -= 1
            right += 1
        return found

    total = 0
    for i in range(len(s)):
        total += expand(i, i)               # odd length
        total += expand(i, i + 1)           # even length
    return total


# ---------------- Test ----------------
if __name__ == "__main__":
    for s in ("abc", "aaa"):                # expected 3, 6
        print("Brute  :", count_substrings_brute(s))
        print("Optimal:", count_substrings_optimal(s))

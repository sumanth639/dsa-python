"""
#65  Valid Palindrome   [Easy | Must]
Category : Strings  ->  Two Pointers
Link     : https://leetcode.com/problems/valid-palindrome/
Problem  : Is the string a palindrome when we ignore case and non-alphanumeric characters?

How to run (open a terminal inside the "python" folder):
    python3 02_strings/065_valid_palindrome.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: build a cleaned copy (letters/digits only, lowercase) and compare it with its reverse.
# Time: O(n)   Space: O(n)
def is_palindrome_brute(s):
    cleaned = ""
    for ch in s:
        if ch.isalnum():
            cleaned += ch.lower()
    return cleaned == cleaned[::-1]


# ---------------- Approach 2: Optimal (Two Pointers, no extra string) ----------------
# Idea: move two pointers inward, skipping characters that are not letters/digits.
# Time: O(n)   Space: O(1)
def is_palindrome_optimal(s):
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True


# ---------------- Test ----------------
if __name__ == "__main__":
    for s in ("A man, a plan, a canal: Panama", "race a car"):     # expected True, False
        print("Brute  :", is_palindrome_brute(s))
        print("Optimal:", is_palindrome_optimal(s))

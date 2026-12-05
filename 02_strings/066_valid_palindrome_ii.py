"""
#66  Valid Palindrome II   [Easy | Must]
Category : Strings  ->  Two Pointers
Link     : https://leetcode.com/problems/valid-palindrome-ii/
Problem  : Can the string become a palindrome after deleting AT MOST one character?

How to run (open a terminal inside the "python" folder):
    python3 02_strings/066_valid_palindrome_ii.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: try deleting every single character and check if the rest is a palindrome.
# Time: O(n^2)   Space: O(n)
def valid_palindrome_brute(s):
    if s == s[::-1]:
        return True
    for i in range(len(s)):
        trimmed = s[:i] + s[i + 1:]         # string without character i
        if trimmed == trimmed[::-1]:
            return True
    return False


# ---------------- Approach 2: Optimal (Two Pointers, one skip) ----------------
# Idea: walk inward from both ends. At the FIRST mismatch we may skip either the
#       left or the right character - check if one of the two remaining parts is a palindrome.
# Time: O(n)   Space: O(1)
def valid_palindrome_optimal(s):
    def is_pal(left, right):
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True

    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return is_pal(left + 1, right) or is_pal(left, right - 1)
        left += 1
        right -= 1
    return True


# ---------------- Test ----------------
if __name__ == "__main__":
    for s in ("aba", "abca", "abc"):        # expected True, True, False
        print("Brute  :", valid_palindrome_brute(s))
        print("Optimal:", valid_palindrome_optimal(s))

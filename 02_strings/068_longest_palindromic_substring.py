"""
#68  Longest Palindromic Substring   [Medium | Must]
Category : Strings  ->  Two Pointers
Link     : https://leetcode.com/problems/longest-palindromic-substring/
Problem  : Return the longest palindromic substring of s.

How to run (open a terminal inside the "python" folder):
    python3 02_strings/068_longest_palindromic_substring.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: check every substring and keep the longest one that is a palindrome.
# Time: O(n^3)   Space: O(1)
def longest_palindrome_brute(s):
    best = ""
    for start in range(len(s)):
        for end in range(start, len(s)):
            piece = s[start:end + 1]
            if piece == piece[::-1] and len(piece) > len(best):
                best = piece
    return best


# ---------------- Approach 2: Optimal (Expand Around Centre) ----------------
# Idea: every palindrome has a centre. Try each position as an odd centre and each
#       gap as an even centre, and expand outward while the characters match.
# Time: O(n^2)   Space: O(1)
def longest_palindrome_optimal(s):
    def expand(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left + 1:right]            # last valid palindrome

    best = ""
    for i in range(len(s)):
        odd = expand(i, i)                  # centre is one character
        even = expand(i, i + 1)             # centre is between two characters
        for candidate in (odd, even):
            if len(candidate) > len(best):
                best = candidate
    return best


# ---------------- Test ----------------
if __name__ == "__main__":
    s = "cbbd"                              # expected "bb"
    print("Brute  :", longest_palindrome_brute(s))
    print("Optimal:", longest_palindrome_optimal(s))
    s = "racecar"                           # expected "racecar"
    print("Brute  :", longest_palindrome_brute(s))
    print("Optimal:", longest_palindrome_optimal(s))

"""
#71  Longest Repeating Character Replacement   [Medium | Must]
Category : Strings  ->  Sliding Window
Link     : https://leetcode.com/problems/longest-repeating-character-replacement/
Problem  : Replace at most k letters to make the longest run of one repeated letter. Return its length.

How to run (open a terminal inside the "python" folder):
    python3 02_strings/071_longest_repeating_character_replacement.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every substring, count its most frequent letter. The substring is valid
#       if (length - most frequent count) <= k replacements.
# Time: O(n^2 * 26)   Space: O(1)
def character_replacement_brute(s, k):
    best = 0
    for start in range(len(s)):
        count = {}
        most = 0
        for end in range(start, len(s)):
            count[s[end]] = count.get(s[end], 0) + 1
            most = max(most, count[s[end]])
            if (end - start + 1) - most <= k:       # enough replacements available
                best = max(best, end - start + 1)
    return best


# ---------------- Approach 2: Optimal (Variable Sliding Window) ----------------
# Idea: window is valid when (window length - count of its most frequent letter) <= k.
#       Expand right; when invalid, shrink from the left.
# Time: O(n)   Space: O(1)
def character_replacement_optimal(s, k):
    count = {}
    left = 0
    most = 0                                # highest count of one letter seen in any window
    best = 0
    for right in range(len(s)):
        count[s[right]] = count.get(s[right], 0) + 1
        most = max(most, count[s[right]])
        while (right - left + 1) - most > k:        # too many replacements needed
            count[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


# ---------------- Test ----------------
if __name__ == "__main__":
    s, k = "AABABBA", 1                     # expected 4
    print("Brute  :", character_replacement_brute(s, k))
    print("Optimal:", character_replacement_optimal(s, k))

"""
#70  Longest Substring Without Repeating Characters   [Medium | Must]
Category : Strings  ->  Sliding Window
Link     : https://leetcode.com/problems/longest-substring-without-repeating-characters/
Problem  : Length of the longest substring with no repeating characters.

How to run (open a terminal inside the "python" folder):
    python3 02_strings/070_longest_substring_without_repeating_characters.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: from every start index extend right until a repeated letter appears.
# Time: O(n^2)   Space: O(n)
def length_of_longest_substring_brute(s):
    best = 0
    for start in range(len(s)):
        seen = set()
        for end in range(start, len(s)):
            if s[end] in seen:              # repeat -> this start cannot grow further
                break
            seen.add(s[end])
            best = max(best, end - start + 1)
    return best


# ---------------- Approach 2: Optimal (Sliding Window + last index map) ----------------
# Idea: remember the last index where each letter appeared. If the current letter
#       was seen inside the window, jump 'left' just past that old position.
# Time: O(n)   Space: O(n)
def length_of_longest_substring_optimal(s):
    last_index = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last_index and last_index[ch] >= left:
            left = last_index[ch] + 1       # move past the earlier duplicate
        last_index[ch] = right
        best = max(best, right - left + 1)
    return best


# ---------------- Test ----------------
if __name__ == "__main__":
    for s in ("abcabcbb", "bbbbb", "pwwkew"):       # expected 3, 1, 3
        print("Brute  :", length_of_longest_substring_brute(s))
        print("Optimal:", length_of_longest_substring_optimal(s))

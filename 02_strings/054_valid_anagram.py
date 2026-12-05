"""
#54  Valid Anagram   [Easy | Must]
Category : Strings  ->  Counting / Frequency
Link     : https://leetcode.com/problems/valid-anagram/
Problem  : Return True if t is an anagram of s (same letters, same counts).

How to run (open a terminal inside the "python" folder):
    python3 02_strings/054_valid_anagram.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: if two strings are anagrams, their sorted letters are identical.
# Time: O(n log n)   Space: O(n)
def is_anagram_brute(s, t):
    return sorted(s) == sorted(t)


# ---------------- Approach 2: Optimal (Frequency counting) ----------------
# Idea: count letters of s (+1) and of t (-1). All counts must end at 0.
# Time: O(n)   Space: O(1) (at most 26 letters)
def is_anagram_optimal(s, t):
    if len(s) != len(t):
        return False
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1
    for ch in t:
        if count.get(ch, 0) == 0:           # t has a letter s does not have (or too many)
            return False
        count[ch] -= 1
    return True


# ---------------- Test ----------------
if __name__ == "__main__":
    print("Brute  :", is_anagram_brute("anagram", "nagaram"))     # expected True
    print("Optimal:", is_anagram_optimal("anagram", "nagaram"))
    print("Brute  :", is_anagram_brute("rat", "car"))             # expected False
    print("Optimal:", is_anagram_optimal("rat", "car"))

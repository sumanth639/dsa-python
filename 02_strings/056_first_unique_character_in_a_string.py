"""
#56  First Unique Character in a String   [Easy | Must]
Category : Strings  ->  Counting / Frequency
Link     : https://leetcode.com/problems/first-unique-character-in-a-string/
Problem  : Return the index of the first character that appears only once (or -1).

How to run (open a terminal inside the "python" folder):
    python3 02_strings/056_first_unique_character_in_a_string.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for each character, count how often it appears in the whole string.
# Time: O(n^2)   Space: O(1)
def first_uniq_char_brute(s):
    for i in range(len(s)):
        if s.count(s[i]) == 1:
            return i
    return -1


# ---------------- Approach 2: Optimal (count once, then scan) ----------------
# Idea: pass 1 builds a frequency map. Pass 2 returns the first index with count 1.
# Time: O(n)   Space: O(1) (26 letters)
def first_uniq_char_optimal(s):
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1
    for i, ch in enumerate(s):
        if count[ch] == 1:
            return i
    return -1


# ---------------- Test ----------------
if __name__ == "__main__":
    for s in ("leetcode", "loveleetcode", "aabb"):      # expected 0, 2, -1
        print("Brute  :", first_uniq_char_brute(s))
        print("Optimal:", first_uniq_char_optimal(s))

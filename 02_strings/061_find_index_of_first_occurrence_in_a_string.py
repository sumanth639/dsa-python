"""
#61  Find Index of First Occurrence in a String   [Easy | Must]
Category : Strings  ->  Searching / Pattern Matching
Link     : https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/
Problem  : Return the index of the first occurrence of needle in haystack, or -1.

How to run (open a terminal inside the "python" folder):
    python3 02_strings/061_find_index_of_first_occurrence_in_a_string.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: try every start position and compare character by character.
# Time: O(n * m)   Space: O(1)
def str_str_brute(haystack, needle):
    n, m = len(haystack), len(needle)
    for start in range(n - m + 1):
        match = True
        for j in range(m):
            if haystack[start + j] != needle[j]:
                match = False
                break
        if match:
            return start
    return -1


# ---------------- Approach 2: Optimal (KMP) ----------------
# Idea: build an LPS table = for each position, the length of the longest proper
#       prefix of needle that is also a suffix. On a mismatch we use it to jump
#       back in needle instead of restarting, so haystack is scanned only once.
# Time: O(n + m)   Space: O(m)
def build_lps(pattern):
    lps = [0] * len(pattern)
    length = 0                              # length of the current matching prefix
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length > 0:
            length = lps[length - 1]        # fall back to a shorter prefix
        else:
            lps[i] = 0
            i += 1
    return lps


def str_str_optimal(haystack, needle):
    if needle == "":
        return 0
    lps = build_lps(needle)
    j = 0                                   # how many needle characters matched so far
    for i in range(len(haystack)):
        while j > 0 and haystack[i] != needle[j]:
            j = lps[j - 1]                  # mismatch -> fall back
        if haystack[i] == needle[j]:
            j += 1
        if j == len(needle):                # whole needle matched
            return i - len(needle) + 1
    return -1


# ---------------- Test ----------------
if __name__ == "__main__":
    for h, nd in (("sadbutsad", "sad"), ("leetcode", "leeto")):    # expected 0, -1
        print("Brute  :", str_str_brute(h, nd))
        print("Optimal:", str_str_optimal(h, nd))

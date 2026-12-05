"""
#60  Longest Common Prefix   [Easy | Must]
Category : Strings  ->  Searching / Pattern Matching
Link     : https://leetcode.com/problems/longest-common-prefix/
Problem  : Find the longest common prefix among an array of strings.

How to run (open a terminal inside the "python" folder):
    python3 02_strings/060_longest_common_prefix.py
"""

# ---------------- Approach 1: Brute Force (Horizontal shrinking) ----------------
# Idea: assume the whole first word is the prefix; shrink it until every word starts with it.
# Time: O(total characters)   Space: O(1)
def longest_common_prefix_brute(strs):
    prefix = strs[0]
    for word in strs[1:]:
        while not word.startswith(prefix):  # shrink until it matches this word
            prefix = prefix[:-1]
            if prefix == "":
                return ""
    return prefix


# ---------------- Approach 2: Optimal (Sort, compare first & last) ----------------
# Idea: after sorting, the first and last words are the MOST different.
#       Their common prefix is the common prefix of the whole list.
# Time: O(n log n * m)   Space: O(1)
def longest_common_prefix_optimal(strs):
    strs = sorted(strs)
    first, last = strs[0], strs[-1]
    i = 0
    while i < len(first) and i < len(last) and first[i] == last[i]:
        i += 1
    return first[:i]


# ---------------- Test ----------------
if __name__ == "__main__":
    for strs in (["flower", "flow", "flight"], ["dog", "racecar", "car"]):  # expected "fl", ""
        print("Brute  :", repr(longest_common_prefix_brute(strs)))
        print("Optimal:", repr(longest_common_prefix_optimal(strs)))

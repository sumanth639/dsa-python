"""
#59  Find All Anagrams in a String   [Medium | Must]
Category : Strings  ->  Counting / Frequency
Link     : https://leetcode.com/problems/find-all-anagrams-in-a-string/
Problem  : Return the start indices of all anagrams of p inside s.

How to run (open a terminal inside the "python" folder):
    python3 02_strings/059_find_all_anagrams_in_a_string.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every window of length len(p), sort it and compare with sorted p.
# Time: O(n * k log k)   Space: O(k)
def find_anagrams_brute(s, p):
    k = len(p)
    sorted_p = sorted(p)
    result = []
    for start in range(len(s) - k + 1):
        if sorted(s[start:start + k]) == sorted_p:
            result.append(start)
    return result


# ---------------- Approach 2: Optimal (Fixed Sliding Window + counts) ----------------
# Idea: keep letter counts of the current window. Slide by one: add the new letter,
#       remove the old one. Compare the two 26-length count lists.
# Time: O(n * 26)   Space: O(1)
def find_anagrams_optimal(s, p):
    k = len(p)
    if k > len(s):
        return []
    need = [0] * 26
    window = [0] * 26
    for ch in p:
        need[ord(ch) - 97] += 1
    result = []
    for i, ch in enumerate(s):
        window[ord(ch) - 97] += 1           # letter enters the window
        if i >= k:
            window[ord(s[i - k]) - 97] -= 1 # letter leaves the window
        if i >= k - 1 and window == need:   # window is full and matches
            result.append(i - k + 1)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    s, p = "cbaebabacd", "abc"              # expected [0, 6]
    print("Brute  :", find_anagrams_brute(s, p))
    print("Optimal:", find_anagrams_optimal(s, p))

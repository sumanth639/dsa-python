"""
#73  Minimum Window Substring   [Hard | Stretch]
Category : Strings  ->  Sliding Window
Link     : https://leetcode.com/problems/minimum-window-substring/
Problem  : Find the smallest substring of s that contains every character of t (with multiplicity).

How to run (open a terminal inside the "python" folder):
    python3 02_strings/073_minimum_window_substring.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: check every substring; keep the shortest one that contains all letters of t.
# Time: O(n^3)   Space: O(m)
def min_window_brute(s, t):
    def contains_all(piece):
        need = {}
        for ch in t:
            need[ch] = need.get(ch, 0) + 1
        for ch in piece:
            if ch in need:
                need[ch] -= 1
        return all(v <= 0 for v in need.values())

    best = ""
    for start in range(len(s)):
        for end in range(start, len(s)):
            piece = s[start:end + 1]
            if (best == "" or len(piece) < len(best)) and contains_all(piece):
                best = piece
    return best


# ---------------- Approach 2: Optimal (Variable Sliding Window) ----------------
# Idea: 'missing' = how many required letters we still lack. Expand right until
#       missing == 0 (window valid), then shrink left as far as possible while still valid.
# Time: O(n + m)   Space: O(m)
def min_window_optimal(s, t):
    need = {}
    for ch in t:
        need[ch] = need.get(ch, 0) + 1
    missing = len(t)                        # total letters still required
    left = 0
    best_start, best_len = 0, float("inf")
    for right, ch in enumerate(s):
        if need.get(ch, 0) > 0:             # this letter was really needed
            missing -= 1
        need[ch] = need.get(ch, 0) - 1      # may go negative = extra copies
        while missing == 0:                 # window is valid -> try to shrink
            if right - left + 1 < best_len:
                best_start, best_len = left, right - left + 1
            need[s[left]] += 1
            if need[s[left]] > 0:           # we just removed a needed letter
                missing += 1
            left += 1
    return "" if best_len == float("inf") else s[best_start:best_start + best_len]


# ---------------- Test ----------------
if __name__ == "__main__":
    s, t = "ADOBECODEBANC", "ABC"           # expected "BANC"
    print("Brute  :", min_window_brute(s, t))
    print("Optimal:", min_window_optimal(s, t))

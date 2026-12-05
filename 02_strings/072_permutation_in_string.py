"""
#72  Permutation in String   [Medium | Must]
Category : Strings  ->  Sliding Window
Link     : https://leetcode.com/problems/permutation-in-string/
Problem  : Does s2 contain a permutation of s1 as a substring?

How to run (open a terminal inside the "python" folder):
    python3 02_strings/072_permutation_in_string.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every window of length len(s1) in s2, sort it and compare with sorted s1.
# Time: O(n * k log k)   Space: O(k)
def check_inclusion_brute(s1, s2):
    k = len(s1)
    target = sorted(s1)
    for start in range(len(s2) - k + 1):
        if sorted(s2[start:start + k]) == target:
            return True
    return False


# ---------------- Approach 2: Optimal (Fixed Sliding Window + counts) ----------------
# Idea: slide a window of length len(s1) over s2, updating 26 letter counts in O(1).
#       A window is a permutation when its counts equal s1's counts.
# Time: O(n * 26)   Space: O(1)
def check_inclusion_optimal(s1, s2):
    k = len(s1)
    if k > len(s2):
        return False
    need = [0] * 26
    window = [0] * 26
    for ch in s1:
        need[ord(ch) - 97] += 1
    for i, ch in enumerate(s2):
        window[ord(ch) - 97] += 1
        if i >= k:
            window[ord(s2[i - k]) - 97] -= 1
        if window == need:
            return True
    return False


# ---------------- Test ----------------
if __name__ == "__main__":
    print("Brute  :", check_inclusion_brute("ab", "eidbaooo"))    # expected True
    print("Optimal:", check_inclusion_optimal("ab", "eidbaooo"))
    print("Brute  :", check_inclusion_brute("ab", "eidboaoo"))    # expected False
    print("Optimal:", check_inclusion_optimal("ab", "eidboaoo"))

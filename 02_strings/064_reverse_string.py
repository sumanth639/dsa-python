"""
#64  Reverse String   [Easy | Must]
Category : Strings  ->  Two Pointers
Link     : https://leetcode.com/problems/reverse-string/
Problem  : Reverse a list of characters in-place.

How to run (open a terminal inside the "python" folder):
    python3 02_strings/064_reverse_string.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: copy the characters into a new list in reverse order, then copy back.
# Time: O(n)   Space: O(n)
def reverse_string_brute(s):
    reversed_copy = []
    for i in range(len(s) - 1, -1, -1):
        reversed_copy.append(s[i])
    for i in range(len(s)):
        s[i] = reversed_copy[i]
    return s


# ---------------- Approach 2: Optimal (Two Pointers, in-place) ----------------
# Idea: swap the first and last, then move both pointers towards the middle.
# Time: O(n)   Space: O(1)
def reverse_string_optimal(s):
    left, right = 0, len(s) - 1
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1
    return s


# ---------------- Test ----------------
if __name__ == "__main__":
    s = ["h", "e", "l", "l", "o"]           # expected ['o','l','l','e','h']
    print("Brute  :", reverse_string_brute(s[:]))
    print("Optimal:", reverse_string_optimal(s[:]))

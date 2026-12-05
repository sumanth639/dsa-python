"""
#63  Shortest Palindrome (KMP)   [Hard | Stretch]
Category : Strings  ->  Searching / Pattern Matching
Link     : https://leetcode.com/problems/shortest-palindrome/
Problem  : Add the fewest characters IN FRONT of s to make it a palindrome; return the result.

How to run (open a terminal inside the "python" folder):
    python3 02_strings/063_shortest_palindrome_kmp.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: find the longest prefix of s that is already a palindrome (check from the
#       longest down). Reverse the remaining tail and put it in front.
# Time: O(n^2)   Space: O(n)
def shortest_palindrome_brute(s):
    for end in range(len(s), 0, -1):
        prefix = s[:end]
        if prefix == prefix[::-1]:          # longest palindromic prefix found
            return s[end:][::-1] + s
    return s


# ---------------- Approach 2: Optimal (KMP prefix table) ----------------
# Idea: the longest palindromic prefix of s = the longest prefix of s that equals a
#       suffix of reverse(s). Build  s + "#" + reverse(s)  and read its LPS value.
# Time: O(n)   Space: O(n)
def shortest_palindrome_optimal(s):
    combined = s + "#" + s[::-1]
    lps = [0] * len(combined)
    length = 0
    i = 1
    while i < len(combined):                # standard LPS (prefix function) builder
        if combined[i] == combined[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length > 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1
    palindromic_prefix_len = lps[-1]
    return s[palindromic_prefix_len:][::-1] + s


# ---------------- Test ----------------
if __name__ == "__main__":
    for s in ("aacecaaa", "abcd"):          # expected "aaacecaaa", "dcbabcd"
        print("Brute  :", shortest_palindrome_brute(s))
        print("Optimal:", shortest_palindrome_optimal(s))

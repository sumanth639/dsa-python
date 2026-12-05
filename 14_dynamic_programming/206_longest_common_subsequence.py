"""
#206  Longest Common Subsequence   [Medium | Must]
Category : Dynamic Programming  ->  Subsequence / String DP
Link     : https://leetcode.com/problems/longest-common-subsequence/
Problem  : Return the length of the longest common subsequence of two strings.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/206_longest_common_subsequence.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: compare the first characters. Equal -> 1 + LCS of the rest of both.
#       Different -> the better of dropping a character from one string or the other.
# Time: O(2^(m+n))   Space: O(m+n)
def longest_common_subsequence_brute(text1, text2):
    def lcs(i, j):
        if i == len(text1) or j == len(text2):
            return 0
        if text1[i] == text2[j]:
            return 1 + lcs(i + 1, j + 1)
        return max(lcs(i + 1, j), lcs(i, j + 1))

    return lcs(0, 0)


# ---------------- Approach 2: Optimal (bottom-up DP table) ----------------
# Idea: dp[i][j] = LCS of the first i chars of text1 and the first j chars of text2.
#       Match -> dp[i-1][j-1] + 1.  No match -> max(dp[i-1][j], dp[i][j-1]).
# Time: O(m*n)   Space: O(n) (we keep only two rows)
def longest_common_subsequence_optimal(text1, text2):
    previous = [0] * (len(text2) + 1)
    for i in range(1, len(text1) + 1):
        current = [0] * (len(text2) + 1)
        for j in range(1, len(text2) + 1):
            if text1[i - 1] == text2[j - 1]:
                current[j] = previous[j - 1] + 1
            else:
                current[j] = max(previous[j], current[j - 1])
        previous = current
    return previous[len(text2)]


# ---------------- Test ----------------
if __name__ == "__main__":
    for a, b in (("abcde", "ace"), ("abc", "abc"), ("abc", "def")):    # expected 3, 3, 0
        print("Brute  :", longest_common_subsequence_brute(a, b))
        print("Optimal:", longest_common_subsequence_optimal(a, b))

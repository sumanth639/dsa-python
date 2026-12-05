"""
#208  Longest Palindromic Subsequence   [Medium | Should]
Category : Dynamic Programming  ->  Subsequence / String DP
Link     : https://leetcode.com/problems/longest-palindromic-subsequence/
Problem  : Return the length of the longest palindromic SUBSEQUENCE of s.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/208_longest_palindromic_subsequence.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: compare the two ends. Equal -> 2 + best of the inside. Different -> the better of
#       dropping the left end or the right end.
# Time: O(2^n)   Space: O(n)
def longest_palindrome_subseq_brute(s):
    def best(i, j):
        if i > j:
            return 0
        if i == j:
            return 1
        if s[i] == s[j]:
            return 2 + best(i + 1, j - 1)
        return max(best(i + 1, j), best(i, j - 1))

    return best(0, len(s) - 1)


# ---------------- Approach 2: Optimal (bottom-up DP) ----------------
# Idea: dp[i][j] = longest palindromic subsequence inside s[i..j].
#       Same rules as the recursion, filled from short ranges to long ranges.
# Time: O(n^2)   Space: O(n^2)
def longest_palindrome_subseq_optimal(s):
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        dp[i][i] = 1                        # a single character is a palindrome
        for j in range(i + 1, n):
            if s[i] == s[j]:
                dp[i][j] = 2 + dp[i + 1][j - 1]
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])
    return dp[0][n - 1]


# ---------------- Test ----------------
if __name__ == "__main__":
    for s in ("bbbab", "cbbd", "a"):        # expected 4, 2, 1
        print("Brute  :", longest_palindrome_subseq_brute(s))
        print("Optimal:", longest_palindrome_subseq_optimal(s))

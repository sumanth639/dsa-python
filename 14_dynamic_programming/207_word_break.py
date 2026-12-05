"""
#207  Word Break   [Medium | Must]
Category : Dynamic Programming  ->  Subsequence / String DP
Link     : https://leetcode.com/problems/word-break/
Problem  : Can the string s be split into a sequence of dictionary words?

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/207_word_break.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: try every prefix of the remaining string; if it is a word, recurse on the rest.
# Time: O(2^n)   Space: O(n)
def word_break_brute(s, word_dict):
    words = set(word_dict)

    def can_break(start):
        if start == len(s):
            return True                     # reached the end exactly
        for end in range(start + 1, len(s) + 1):
            if s[start:end] in words and can_break(end):
                return True
        return False

    return can_break(0)


# ---------------- Approach 2: Optimal (bottom-up DP) ----------------
# Idea: dp[i] = "can the first i characters be split into words?".
#       dp[i] is true if some earlier dp[j] is true and s[j:i] is a word.
# Time: O(n^2)   Space: O(n)
def word_break_optimal(s, word_dict):
    words = set(word_dict)
    dp = [False] * (len(s) + 1)
    dp[0] = True                            # the empty prefix is fine
    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    return dp[len(s)]


# ---------------- Test ----------------
if __name__ == "__main__":
    tests = [("leetcode", ["leet", "code"]), ("applepenapple", ["apple", "pen"]),
             ("catsandog", ["cats", "dog", "sand", "and", "cat"])]      # expected True, True, False
    for s, words in tests:
        print("Brute  :", word_break_brute(s, words))
        print("Optimal:", word_break_optimal(s, words))

"""
#193  Decode Ways   [Medium | Must]
Category : Dynamic Programming  ->  1D / Fibonacci Style
Link     : https://leetcode.com/problems/decode-ways/
Problem  : Count the ways to decode a digit string where 1->A, 2->B, ... 26->Z.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/193_decode_ways.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: at position i, decode ONE digit (if it is not '0') or TWO digits (if they form 10..26).
#       Count all the ways to reach the end.
# Time: O(2^n)   Space: O(n)
def num_decodings_brute(s):
    def ways_from(i):
        if i == len(s):
            return 1                        # reached the end: one complete decoding
        if s[i] == "0":
            return 0                        # '0' alone is not a letter
        total = ways_from(i + 1)            # take one digit
        if i + 1 < len(s) and 10 <= int(s[i:i + 2]) <= 26:
            total += ways_from(i + 2)       # take two digits
        return total

    return ways_from(0)


# ---------------- Approach 2: Optimal (bottom-up DP, two variables) ----------------
# Idea: dp[i] = ways to decode the first i characters.
#       dp[i] += dp[i-1] if s[i-1] != '0';   dp[i] += dp[i-2] if s[i-2..i-1] is 10..26.
# Time: O(n)   Space: O(1)
def num_decodings_optimal(s):
    if s[0] == "0":
        return 0
    prev2, prev1 = 1, 1                     # dp[i-2], dp[i-1]  (dp[0] = 1 for the empty string)
    for i in range(2, len(s) + 1):
        current = 0
        if s[i - 1] != "0":                 # last digit alone is valid
            current += prev1
        if 10 <= int(s[i - 2:i]) <= 26:     # last two digits are valid
            current += prev2
        prev2, prev1 = prev1, current
    return prev1


# ---------------- Test ----------------
if __name__ == "__main__":
    for s in ("12", "226", "06", "11106"):  # expected 2, 3, 0, 2
        print("Brute  :", num_decodings_brute(s))
        print("Optimal:", num_decodings_optimal(s))

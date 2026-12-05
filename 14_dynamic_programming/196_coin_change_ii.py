"""
#196  Coin Change II   [Medium | Should]
Category : Dynamic Programming  ->  Knapsack / Subset Sum
Link     : https://leetcode.com/problems/coin-change-ii/
Problem  : Count the combinations of coins (unlimited supply) that make up the amount. Order does not matter.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/196_coin_change_ii.py
"""

# ---------------- Approach 1: Brute Force (recursion over coin index) ----------------
# Idea: at coin index i, either USE this coin again (stay on i) or MOVE ON to the next coin.
#       Fixing the order of coins makes every combination count exactly once.
# Time: exponential   Space: O(amount)
def change_brute(amount, coins):
    def count(i, remaining):
        if remaining == 0:
            return 1                        # found a valid combination
        if remaining < 0 or i == len(coins):
            return 0
        use = count(i, remaining - coins[i])    # use coin i (and maybe again)
        skip = count(i + 1, remaining)          # never use coin i from now on
        return use + skip

    return count(0, amount)


# ---------------- Approach 2: Optimal (1D DP, coins in the OUTER loop) ----------------
# Idea: dp[a] = number of combinations that make a. Process ONE coin at a time:
#       for a from coin to amount: dp[a] += dp[a - coin]. Coin order outside = no duplicates.
# Time: O(amount * coins)   Space: O(amount)
def change_optimal(amount, coins):
    dp = [0] * (amount + 1)
    dp[0] = 1                               # one way to make 0: use no coins
    for coin in coins:
        for a in range(coin, amount + 1):
            dp[a] += dp[a - coin]
    return dp[amount]


# ---------------- Test ----------------
if __name__ == "__main__":
    for amount, coins in ((5, [1, 2, 5]), (3, [2]), (10, [10])):    # expected 4, 0, 1
        print("Brute  :", change_brute(amount, coins))
        print("Optimal:", change_optimal(amount, coins))

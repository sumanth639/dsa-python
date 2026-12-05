"""
#195  Coin Change   [Medium | Must]
Category : Dynamic Programming  ->  Knapsack / Subset Sum
Link     : https://leetcode.com/problems/coin-change/
Problem  : Fewest coins needed to make an amount (unlimited coins of each kind); -1 if impossible.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/195_coin_change.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: to make 'amount', try every coin as the LAST coin: 1 + fewest coins for (amount - coin).
# Time: O(coins^amount)   Space: O(amount)
def coin_change_brute(coins, amount):
    def fewest(remaining):
        if remaining == 0:
            return 0
        best = float("inf")
        for coin in coins:
            if coin <= remaining:
                best = min(best, 1 + fewest(remaining - coin))
        return best

    result = fewest(amount)
    return -1 if result == float("inf") else result


# ---------------- Approach 2: Optimal (bottom-up DP) ----------------
# Idea: dp[a] = fewest coins to make amount a. dp[a] = 1 + min(dp[a - coin]) over all coins.
#       Fill a = 1, 2, ..., amount in order.
# Time: O(amount * coins)   Space: O(amount)
def coin_change_optimal(coins, amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0                               # zero coins make amount 0
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a and dp[a - coin] + 1 < dp[a]:
                dp[a] = dp[a - coin] + 1
    return -1 if dp[amount] == float("inf") else dp[amount]


# ---------------- Test ----------------
if __name__ == "__main__":
    for coins, amount in (([1, 2, 5], 11), ([2], 3), ([1], 0)):     # expected 3, -1, 0
        print("Brute  :", coin_change_brute(coins, amount))
        print("Optimal:", coin_change_optimal(coins, amount))

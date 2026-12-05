"""
#30  Best Time to Buy and Sell Stock   [Easy | Must]
Category : Arrays  ->  Sliding Window
Link     : https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
Problem  : Prices[i] is the stock price on day i. Buy once, sell later - return the maximum profit.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/030_best_time_to_buy_and_sell_stock.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: try every (buy day, sell day) pair with buy before sell.
# Time: O(n^2)   Space: O(1)
def max_profit_brute(prices):
    best = 0
    n = len(prices)
    for buy in range(n):
        for sell in range(buy + 1, n):
            best = max(best, prices[sell] - prices[buy])
    return best


# ---------------- Approach 2: Optimal (one pass) ----------------
# Idea: walk through the days, remember the cheapest price so far.
#       Profit if we sell today = today's price - cheapest so far.
# Time: O(n)   Space: O(1)
def max_profit_optimal(prices):
    cheapest = float("inf")
    best = 0
    for price in prices:
        cheapest = min(cheapest, price)         # best day to have bought
        best = max(best, price - cheapest)      # profit if we sell today
    return best


# ---------------- Test ----------------
if __name__ == "__main__":
    prices = [7, 1, 5, 3, 6, 4]             # expected 5
    print("Brute  :", max_profit_brute(prices))
    print("Optimal:", max_profit_optimal(prices))

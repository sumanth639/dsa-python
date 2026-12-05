"""
#213  Best Time to Buy and Sell Stock II   [Medium | Must]
Category : Dynamic Programming  ->  Stock Series
Link     : https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/
Problem  : Stock prices per day. You may buy and sell as many times as you like (one share at a time). Max profit?

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/213_best_time_to_buy_and_sell_stock_ii.py
"""

# ---------------- Approach 1: Brute Force (recursion: buy / sell / wait) ----------------
# Idea: on each day, if holding a share you may SELL or WAIT; if not holding you may BUY or WAIT.
#       Try all choices and keep the best profit.
# Time: O(2^n)   Space: O(n)
def max_profit_ii_brute(prices):
    def best(day, holding):
        if day == len(prices):
            return 0
        wait = best(day + 1, holding)
        if holding:
            act = prices[day] + best(day + 1, False)    # sell today
        else:
            act = -prices[day] + best(day + 1, True)    # buy today
        return max(wait, act)

    return best(0, False)


# ---------------- Approach 2: Optimal (Greedy: collect every upward step) ----------------
# Idea: any rise from one day to the next is profit we can capture (buy yesterday, sell
#       today). Add up all positive day-to-day differences.
# Time: O(n)   Space: O(1)
def max_profit_ii_optimal(prices):
    profit = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            profit += prices[i] - prices[i - 1]
    return profit


# ---------------- Test ----------------
if __name__ == "__main__":
    for prices in ([7, 1, 5, 3, 6, 4], [1, 2, 3, 4, 5], [7, 6, 4, 3, 1]):   # expected 7, 4, 0
        print("Brute  :", max_profit_ii_brute(prices))
        print("Optimal:", max_profit_ii_optimal(prices))

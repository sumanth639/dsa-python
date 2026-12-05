"""
#214  Best Time to Buy and Sell Stock with Cooldown   [Medium | Should]
Category : Dynamic Programming  ->  Stock Series
Link     : https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/
Problem  : Unlimited transactions, but after you SELL you must wait one day (cooldown) before buying again. Max profit?

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/214_best_time_to_buy_and_sell_stock_with_cooldown.py
"""

# ---------------- Approach 1: Brute Force (recursion over the day and the state) ----------------
# Idea: states are "holding a share" or "not holding". Selling jumps two days ahead
#       (the cooldown day is skipped).
# Time: O(2^n)   Space: O(n)
def max_profit_cooldown_brute(prices):
    def best(day, holding):
        if day >= len(prices):
            return 0
        wait = best(day + 1, holding)
        if holding:
            act = prices[day] + best(day + 2, False)    # sell, then one cooldown day
        else:
            act = -prices[day] + best(day + 1, True)    # buy
        return max(wait, act)

    return best(0, False)


# ---------------- Approach 2: Optimal (DP with 3 states, O(1) space) ----------------
# Idea: track the best profit when we are: HOLD a share, just SOLD (cooling down), or
#       RESTing (free to buy). Update all three each day.
# Time: O(n)   Space: O(1)
def max_profit_cooldown_optimal(prices):
    hold = float("-inf")                    # best profit while holding a share
    sold = 0                                # best profit on the day we just sold
    rest = 0                                # best profit while not holding and able to buy
    for price in prices:
        prev_sold = sold
        sold = hold + price                 # sell the share we were holding
        hold = max(hold, rest - price)      # keep holding, or buy (only from the rest state)
        rest = max(rest, prev_sold)         # keep resting, or cooldown just ended
    return max(sold, rest)


# ---------------- Test ----------------
if __name__ == "__main__":
    for prices in ([1, 2, 3, 0, 2], [1]):   # expected 3, 0
        print("Brute  :", max_profit_cooldown_brute(prices))
        print("Optimal:", max_profit_cooldown_optimal(prices))

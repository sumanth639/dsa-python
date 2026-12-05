"""
#215  Best Time to Buy and Sell Stock III   [Hard | Stretch]
Category : Dynamic Programming  ->  Stock Series
Link     : https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/
Problem  : Stock prices per day. You may complete at most TWO transactions (buy+sell pairs, no overlap). Max profit?

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/215_best_time_to_buy_and_sell_stock_iii.py
"""

# ---------------- Approach 1: Brute Force (try every split day) ----------------
# Idea: choose a split day. Best profit with ONE transaction on the left part plus the best
#       ONE transaction on the right part. Compute both parts from scratch for every split.
# Time: O(n^2)   Space: O(1)
def max_profit_iii_brute(prices):
    def one_transaction(part):
        best, cheapest = 0, float("inf")
        for price in part:
            cheapest = min(cheapest, price)
            best = max(best, price - cheapest)
        return best

    result = 0
    for split in range(len(prices) + 1):
        result = max(result, one_transaction(prices[:split]) + one_transaction(prices[split:]))
    return result


# ---------------- Approach 2: Optimal (DP with four running values) ----------------
# Idea: track the best "money" after: first buy, first sell, second buy, second sell.
#       Each is built from the previous one as we walk through the days once.
# Time: O(n)   Space: O(1)
def max_profit_iii_optimal(prices):
    buy1 = buy2 = float("-inf")
    sell1 = sell2 = 0
    for price in prices:
        buy1 = max(buy1, -price)            # best after the first buy
        sell1 = max(sell1, buy1 + price)    # best after the first sell
        buy2 = max(buy2, sell1 - price)     # best after the second buy (uses profit of the first)
        sell2 = max(sell2, buy2 + price)    # best after the second sell
    return sell2


# ---------------- Test ----------------
if __name__ == "__main__":
    for prices in ([3, 3, 5, 0, 0, 3, 1, 4], [1, 2, 3, 4, 5], [7, 6, 4, 3, 1]):     # expected 6, 4, 0
        print("Brute  :", max_profit_iii_brute(prices))
        print("Optimal:", max_profit_iii_optimal(prices))

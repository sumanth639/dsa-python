"""
#111  Online Stock Span   [Medium | Should]
Category : Stack & Queue  ->  Monotonic Stack
Link     : https://leetcode.com/problems/online-stock-span/
Problem  : Design StockSpanner: next(price) returns how many consecutive days (including today) the price was <= today's.

How to run (open a terminal inside the "python" folder):
    python3 07_stack_and_queue/111_online_stock_span.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: store every price. For each new price, walk backwards while earlier prices are <= it.
# Time: next() O(n)   Space: O(n)
class StockSpannerBrute:
    def __init__(self):
        self.prices = []

    def next(self, price):
        self.prices.append(price)
        span = 0
        i = len(self.prices) - 1
        while i >= 0 and self.prices[i] <= price:
            span += 1
            i -= 1
        return span


# ---------------- Approach 2: Optimal (Monotonic Stack of (price, span)) ----------------
# Idea: when a new price arrives, pop all smaller-or-equal prices and ADD their spans -
#       they are already counted, so we jump over them in one step.
# Time: amortized O(1) per call   Space: O(n)
class StockSpannerOptimal:
    def __init__(self):
        self.stack = []                     # (price, span) with prices strictly decreasing

    def next(self, price):
        span = 1                            # today counts
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]     # absorb the span of the popped day
        self.stack.append((price, span))
        return span


# ---------------- Test ----------------
if __name__ == "__main__":
    prices = [100, 80, 60, 70, 60, 75, 85]  # expected [1, 1, 1, 2, 1, 4, 6]
    for name, spanner in (("Brute  ", StockSpannerBrute()), ("Optimal", StockSpannerOptimal())):
        print(name + ":", [spanner.next(p) for p in prices])

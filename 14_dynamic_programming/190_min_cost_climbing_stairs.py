"""
#190  Min Cost Climbing Stairs   [Easy | Must]
Category : Dynamic Programming  ->  1D / Fibonacci Style
Link     : https://leetcode.com/problems/min-cost-climbing-stairs/
Problem  : cost[i] is the price of stepping ON stair i. Start at stair 0 or 1, climb 1 or 2 steps, reach the top (past the last stair) as cheaply as possible.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/190_min_cost_climbing_stairs.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: best(i) = cost of standing on stair i + the cheaper of continuing 1 or 2 steps.
#       Try starting at stair 0 and stair 1.
# Time: O(2^n)   Space: O(n)
def min_cost_climbing_stairs_brute(cost):
    n = len(cost)

    def best_from(i):                       # cheapest way to finish if we are standing on stair i
        if i >= n:
            return 0                        # already past the top
        return cost[i] + min(best_from(i + 1), best_from(i + 2))

    return min(best_from(0), best_from(1))


# ---------------- Approach 2: Optimal (bottom-up DP, two variables) ----------------
# Idea: dp[i] = cheapest cost to ARRIVE on stair i = cost[i] + min(dp[i-1], dp[i-2]).
#       The top is reached from either of the last two stairs.
# Time: O(n)   Space: O(1)
def min_cost_climbing_stairs_optimal(cost):
    prev, current = cost[0], cost[1]        # cheapest cost to stand on stair 0 and stair 1
    for i in range(2, len(cost)):
        prev, current = current, cost[i] + min(prev, current)
    return min(prev, current)               # the top can be reached from the last two stairs


# ---------------- Test ----------------
if __name__ == "__main__":
    for cost in ([10, 15, 20], [1, 100, 1, 1, 1, 100, 1, 1, 100, 1]):   # expected 15, 6
        print("Brute  :", min_cost_climbing_stairs_brute(cost))
        print("Optimal:", min_cost_climbing_stairs_optimal(cost))

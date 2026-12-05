"""
#192  House Robber II   [Medium | Must]
Category : Dynamic Programming  ->  1D / Fibonacci Style
Link     : https://leetcode.com/problems/house-robber-ii/
Problem  : Same as House Robber, but the houses form a CIRCLE (first and last are adjacent).

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/192_house_robber_ii.py
"""

# ---------------- Approach 1: Brute Force (recursion on two cases) ----------------
# Idea: the first and last house cannot BOTH be robbed. So the answer is the better of:
#       (a) rob from houses 0..n-2   (b) rob from houses 1..n-1. Use plain recursion for each.
# Time: O(2^n)   Space: O(n)
def rob_circle_brute(nums):
    if len(nums) == 1:
        return nums[0]

    def best_in(houses):
        def go(i):
            if i >= len(houses):
                return 0
            return max(houses[i] + go(i + 2), go(i + 1))
        return go(0)

    return max(best_in(nums[:-1]), best_in(nums[1:]))


# ---------------- Approach 2: Optimal (the same two cases with the linear DP) ----------------
# Idea: reuse the O(n) House Robber DP on the two ranges.
# Time: O(n)   Space: O(1)
def rob_circle_optimal(nums):
    def rob_line(houses):
        skip_prev, take_prev = 0, 0
        for money in houses:
            skip_prev, take_prev = take_prev, max(take_prev, skip_prev + money)
        return take_prev

    if len(nums) == 1:
        return nums[0]
    return max(rob_line(nums[:-1]), rob_line(nums[1:]))


# ---------------- Test ----------------
if __name__ == "__main__":
    for nums in ([2, 3, 2], [1, 2, 3, 1], [1, 2, 3]):   # expected 3, 4, 3
        print("Brute  :", rob_circle_brute(nums))
        print("Optimal:", rob_circle_optimal(nums))

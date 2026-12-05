"""
#197  Target Sum   [Medium | Should]
Category : Dynamic Programming  ->  Knapsack / Subset Sum
Link     : https://leetcode.com/problems/target-sum/
Problem  : Put + or - before every number so the expression equals target. Count the ways.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/197_target_sum.py
"""

# ---------------- Approach 1: Brute Force (recursion trying + and -) ----------------
# Idea: for every number try both signs; count the sign choices that end exactly at target.
# Time: O(2^n)   Space: O(n)
def find_target_sum_ways_brute(nums, target):
    def count(i, current):
        if i == len(nums):
            return 1 if current == target else 0
        return count(i + 1, current + nums[i]) + count(i + 1, current - nums[i])

    return count(0, 0)


# ---------------- Approach 2: Optimal (turn it into a subset-sum DP) ----------------
# Idea: let P = numbers with '+', N = numbers with '-'.  P - N = target and P + N = total,
#       so P = (target + total) / 2.  Now just COUNT the subsets whose sum is P.
# Time: O(n * P)   Space: O(P)
def find_target_sum_ways_optimal(nums, target):
    total = sum(nums)
    if abs(target) > total or (target + total) % 2 == 1:
        return 0
    need = (target + total) // 2
    dp = [0] * (need + 1)
    dp[0] = 1                               # one way to make 0: pick nothing
    for num in nums:
        for s in range(need, num - 1, -1):  # downwards: each number used once
            dp[s] += dp[s - num]
    return dp[need]


# ---------------- Test ----------------
if __name__ == "__main__":
    for nums, target in (([1, 1, 1, 1, 1], 3), ([1], 1), ([1, 0], 1)):      # expected 5, 1, 2
        print("Brute  :", find_target_sum_ways_brute(nums, target))
        print("Optimal:", find_target_sum_ways_optimal(nums, target))

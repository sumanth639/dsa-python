"""
#194  Partition Equal Subset Sum   [Medium | Must]
Category : Dynamic Programming  ->  Knapsack / Subset Sum
Link     : https://leetcode.com/problems/partition-equal-subset-sum/
Problem  : Can the array be split into two subsets with equal sum?

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/194_partition_equal_subset_sum.py
"""

# ---------------- Approach 1: Brute Force (recursion: take or skip each number) ----------------
# Idea: the total must be even; then look for a subset that adds up to total / 2 by trying
#       to take or skip every number.
# Time: O(2^n)   Space: O(n)
def can_partition_brute(nums):
    total = sum(nums)
    if total % 2 == 1:
        return False
    target = total // 2

    def search(i, remaining):
        if remaining == 0:
            return True
        if i == len(nums) or remaining < 0:
            return False
        return search(i + 1, remaining - nums[i]) or search(i + 1, remaining)   # take it / skip it

    return search(0, target)


# ---------------- Approach 2: Optimal (0/1 knapsack DP with a boolean array) ----------------
# Idea: dp[s] = "can some subset make sum s?". For each number, update sums from high to low
#       (so each number is used once): dp[s] = dp[s] or dp[s - number].
# Time: O(n * target)   Space: O(target)
def can_partition_optimal(nums):
    total = sum(nums)
    if total % 2 == 1:
        return False
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True                            # sum 0 is always possible (take nothing)
    for num in nums:
        for s in range(target, num - 1, -1):    # go downwards so 'num' is used at most once
            if dp[s - num]:
                dp[s] = True
    return dp[target]


# ---------------- Test ----------------
if __name__ == "__main__":
    for nums in ([1, 5, 11, 5], [1, 2, 3, 5]):      # expected True, False
        print("Brute  :", can_partition_brute(nums))
        print("Optimal:", can_partition_optimal(nums))

"""
#37  Range Sum Query - Immutable   [Easy | Must]
Category : Arrays  ->  Prefix Sum / Kadane
Link     : https://leetcode.com/problems/range-sum-query-immutable/
Problem  : Design a class that answers many sumRange(left, right) queries on a fixed array.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/037_range_sum_query_immutable.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every query, add the numbers from left to right.
# Time: O(n) per query   Space: O(1)
class NumArrayBrute:
    def __init__(self, nums):
        self.nums = nums

    def sum_range(self, left, right):
        total = 0
        for i in range(left, right + 1):
            total += self.nums[i]
        return total


# ---------------- Approach 2: Optimal (Prefix Sum array) ----------------
# Idea: prefix[i] = sum of the first i numbers. Then sum(left..right) = prefix[right+1] - prefix[left].
# Time: O(n) to build, O(1) per query   Space: O(n)
class NumArrayOptimal:
    def __init__(self, nums):
        self.prefix = [0]                   # prefix[0] = 0 (sum of nothing)
        for num in nums:
            self.prefix.append(self.prefix[-1] + num)

    def sum_range(self, left, right):
        return self.prefix[right + 1] - self.prefix[left]


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [-2, 0, 3, -5, 2, -1]            # expected 1, -1, -3
    brute = NumArrayBrute(nums)
    optimal = NumArrayOptimal(nums)
    for left, right in [(0, 2), (2, 5), (0, 5)]:
        print("Brute  :", brute.sum_range(left, right))
        print("Optimal:", optimal.sum_range(left, right))

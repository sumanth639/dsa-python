"""
#205  Longest Increasing Subsequence   [Medium | Must]
Category : Dynamic Programming  ->  Subsequence / String DP
Link     : https://leetcode.com/problems/longest-increasing-subsequence/
Problem  : Return the length of the longest strictly increasing subsequence.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/205_longest_increasing_subsequence.py
"""

# ---------------- Approach 1: Brute Force (plain recursion: take or skip) ----------------
# Idea: at each number choose to TAKE it (if bigger than the previous taken) or SKIP it.
# Time: O(2^n)   Space: O(n)
def length_of_lis_brute(nums):
    def best(i, previous):
        if i == len(nums):
            return 0
        skip = best(i + 1, previous)
        take = 0
        if nums[i] > previous:
            take = 1 + best(i + 1, nums[i])
        return max(skip, take)

    return best(0, float("-inf"))


# ---------------- Approach 2: Optimal (Patience sorting + binary search) ----------------
# Idea: keep 'tails' where tails[k] = the smallest possible last number of an increasing
#       subsequence of length k+1. For each number, binary-search where it fits and
#       overwrite (or append). The length of 'tails' is the answer.
# Time: O(n log n)   Space: O(n)
from bisect import bisect_left


def length_of_lis_optimal(nums):
    tails = []
    for num in nums:
        position = bisect_left(tails, num)  # first index with tails[index] >= num
        if position == len(tails):
            tails.append(num)               # extends the longest subsequence
        else:
            tails[position] = num           # a smaller tail is always better
    return len(tails)


# ---------------- Test ----------------
if __name__ == "__main__":
    for nums in ([10, 9, 2, 5, 3, 7, 101, 18], [0, 1, 0, 3, 2, 3], [7, 7, 7, 7]):   # expected 4, 4, 1
        print("Brute  :", length_of_lis_brute(nums))
        print("Optimal:", length_of_lis_optimal(nums))

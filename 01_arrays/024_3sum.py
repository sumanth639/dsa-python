"""
#24  3Sum   [Medium | Must]
Category : Arrays  ->  Two Pointers
Link     : https://leetcode.com/problems/3sum/
Problem  : Return all unique triplets in nums that add up to 0.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/024_3sum.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: try every triple (i, j, k). Store sorted tuples in a set to drop duplicates.
# Time: O(n^3)   Space: O(n) for the set
def three_sum_brute(nums):
    n = len(nums)
    found = set()
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if nums[i] + nums[j] + nums[k] == 0:
                    found.add(tuple(sorted((nums[i], nums[j], nums[k]))))
    return [list(t) for t in found]


# ---------------- Approach 2: Optimal (Sort + Two Pointers) ----------------
# Idea: sort. Fix the first number, then use two pointers on the rest to find
#       pairs that sum to -first. Skip equal values to avoid duplicate triplets.
# Time: O(n^2)   Space: O(1) (ignoring output)
def three_sum_optimal(nums):
    nums = sorted(nums)
    result = []
    n = len(nums)
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:    # skip duplicate first numbers
            continue
        left, right = i + 1, n - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total == 0:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:    # skip duplicates
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1
            elif total < 0:
                left += 1                   # need a bigger sum
            else:
                right -= 1                  # need a smaller sum
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [-1, 0, 1, 2, -1, -4]            # expected [[-1,-1,2], [-1,0,1]]
    print("Brute  :", sorted(three_sum_brute(nums)))
    print("Optimal:", sorted(three_sum_optimal(nums)))

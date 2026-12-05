"""
#27  4Sum   [Medium | Should]
Category : Arrays  ->  Two Pointers
Link     : https://leetcode.com/problems/4sum/
Problem  : Return all unique quadruplets in nums that add up to target.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/027_4sum.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: four nested loops over every quadruple; a set removes duplicates.
# Time: O(n^4)   Space: O(n)
def four_sum_brute(nums, target):
    n = len(nums)
    found = set()
    for a in range(n):
        for b in range(a + 1, n):
            for c in range(b + 1, n):
                for d in range(c + 1, n):
                    if nums[a] + nums[b] + nums[c] + nums[d] == target:
                        found.add(tuple(sorted((nums[a], nums[b], nums[c], nums[d]))))
    return [list(t) for t in found]


# ---------------- Approach 2: Optimal (Sort + 2 loops + Two Pointers) ----------------
# Idea: same as 3Sum but with one more fixed number. Sort, fix two numbers,
#       then use two pointers for the remaining pair. Skip duplicates everywhere.
# Time: O(n^3)   Space: O(1) (ignoring output)
def four_sum_optimal(nums, target):
    nums = sorted(nums)
    n = len(nums)
    result = []
    for i in range(n - 3):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        for j in range(i + 1, n - 2):
            if j > i + 1 and nums[j] == nums[j - 1]:
                continue
            left, right = j + 1, n - 1
            while left < right:
                total = nums[i] + nums[j] + nums[left] + nums[right]
                if total == target:
                    result.append([nums[i], nums[j], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif total < target:
                    left += 1
                else:
                    right -= 1
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    nums, target = [1, 0, -1, 0, -2, 2], 0
    # expected [[-2,-1,1,2], [-2,0,0,2], [-1,0,0,1]]
    print("Brute  :", sorted(four_sum_brute(nums, target)))
    print("Optimal:", sorted(four_sum_optimal(nums, target)))

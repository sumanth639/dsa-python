"""
#6  Subarray Sum Equals K   [Medium | Must]
Category : Arrays  ->  Counting / Frequency (HashMap)
Link     : https://leetcode.com/problems/subarray-sum-equals-k/
Problem  : Count the continuous subarrays whose sum equals k.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/006_subarray_sum_equals_k.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: try every start index, keep adding elements, count when sum == k.
# Time: O(n^2)   Space: O(1)
def subarray_sum_brute(nums, k):
    count = 0
    for start in range(len(nums)):
        total = 0
        for end in range(start, len(nums)):
            total += nums[end]              # sum of nums[start..end]
            if total == k:
                count += 1
    return count


# ---------------- Approach 2: Optimal (Prefix Sum + HashMap) ----------------
# Idea: prefix = sum of everything so far. A subarray ending here has sum k
#       if some EARLIER prefix equals (prefix - k). Count how often each prefix occurred.
# Time: O(n)   Space: O(n)
def subarray_sum_optimal(nums, k):
    count = 0
    prefix = 0
    seen = {0: 1}                           # empty prefix (sum 0) has happened once
    for num in nums:
        prefix += num
        count += seen.get(prefix - k, 0)    # how many earlier prefixes make a valid subarray
        seen[prefix] = seen.get(prefix, 0) + 1
    return count


# ---------------- Test ----------------
if __name__ == "__main__":
    nums, k = [1, 2, 3], 3                  # expected 2  ([1,2] and [3])
    print("Brute  :", subarray_sum_brute(nums, k))
    print("Optimal:", subarray_sum_optimal(nums, k))

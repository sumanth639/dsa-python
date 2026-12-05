"""
#36  Running Sum of 1d Array   [Easy | Must]
Category : Arrays  ->  Prefix Sum / Kadane
Link     : https://leetcode.com/problems/running-sum-of-1d-array/
Problem  : Return the running sum of the array: result[i] = nums[0] + ... + nums[i].

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/036_running_sum_of_1d_array.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every index, add up all elements from 0 to that index.
# Time: O(n^2)   Space: O(n) output
def running_sum_brute(nums):
    result = []
    for i in range(len(nums)):
        total = 0
        for j in range(i + 1):              # add nums[0..i]
            total += nums[j]
        result.append(total)
    return result


# ---------------- Approach 2: Optimal (Prefix Sum) ----------------
# Idea: running sum at i = running sum at i-1 + nums[i]. Reuse the previous answer.
# Time: O(n)   Space: O(n) output
def running_sum_optimal(nums):
    result = []
    total = 0
    for num in nums:
        total += num
        result.append(total)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [1, 2, 3, 4]                     # expected [1, 3, 6, 10]
    print("Brute  :", running_sum_brute(nums))
    print("Optimal:", running_sum_optimal(nums))

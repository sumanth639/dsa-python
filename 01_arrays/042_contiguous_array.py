"""
#42  Contiguous Array   [Medium | Should]
Category : Arrays  ->  Prefix Sum / Kadane
Link     : https://leetcode.com/problems/contiguous-array/
Problem  : Binary array: find the longest contiguous subarray with an equal number of 0s and 1s.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/042_contiguous_array.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every subarray count zeros and ones; keep the longest balanced one.
# Time: O(n^2)   Space: O(1)
def find_max_length_brute(nums):
    best = 0
    for start in range(len(nums)):
        zeros = ones = 0
        for end in range(start, len(nums)):
            if nums[end] == 0:
                zeros += 1
            else:
                ones += 1
            if zeros == ones:
                best = max(best, end - start + 1)
    return best


# ---------------- Approach 2: Optimal (Prefix Sum + HashMap) ----------------
# Idea: treat 0 as -1. A balanced subarray has sum 0, which means the running sum
#       is the SAME at its start and its end. Store the first index of each running sum.
# Time: O(n)   Space: O(n)
def find_max_length_optimal(nums):
    first_seen = {0: -1}                    # running sum 0 happened "before index 0"
    running = 0
    best = 0
    for i, num in enumerate(nums):
        running += 1 if num == 1 else -1
        if running in first_seen:           # same sum earlier -> balanced stretch between
            best = max(best, i - first_seen[running])
        else:
            first_seen[running] = i
    return best


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [0, 1, 0, 0, 1, 1, 0]            # expected 6
    print("Brute  :", find_max_length_brute(nums))
    print("Optimal:", find_max_length_optimal(nums))

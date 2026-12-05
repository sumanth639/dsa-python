"""
#8  Majority Element II   [Medium | Should]
Category : Arrays  ->  Counting / Frequency (HashMap)
Link     : https://leetcode.com/problems/majority-element-ii/
Problem  : Return all elements that appear more than n/3 times.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/008_majority_element_ii.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: count every distinct element; keep those with count > n/3.
# Time: O(n^2)   Space: O(1)
def majority_element_ii_brute(nums):
    n = len(nums)
    result = []
    for num in nums:
        if num not in result and nums.count(num) > n // 3:
            result.append(num)
    return result


# ---------------- Approach 2: Optimal (Boyer-Moore with 2 candidates) ----------------
# Idea: at most TWO numbers can appear more than n/3 times. Track two candidates
#       with two counters, then verify them with a second pass.
# Time: O(n)   Space: O(1)
def majority_element_ii_optimal(nums):
    cand1, cand2 = None, None
    count1, count2 = 0, 0
    for num in nums:
        if num == cand1:
            count1 += 1
        elif num == cand2:
            count2 += 1
        elif count1 == 0:
            cand1, count1 = num, 1
        elif count2 == 0:
            cand2, count2 = num, 1
        else:                               # different from both -> cancel one vote each
            count1 -= 1
            count2 -= 1

    # Second pass: candidates are only "possible" winners, so verify them
    n = len(nums)
    result = []
    for cand in (cand1, cand2):
        if cand is not None and nums.count(cand) > n // 3 and cand not in result:
            result.append(cand)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [1, 1, 1, 3, 3, 2, 2, 2]         # expected [1, 2]
    print("Brute  :", sorted(majority_element_ii_brute(nums)))
    print("Optimal:", sorted(majority_element_ii_optimal(nums)))

"""
#23  Two Sum II - Sorted Input   [Medium | Must]
Category : Arrays  ->  Two Pointers
Link     : https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
Problem  : In a sorted array find two numbers adding to target. Return their 1-based indices.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/023_two_sum_ii_sorted_input.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: check every pair.
# Time: O(n^2)   Space: O(1)
def two_sum_sorted_brute(numbers, target):
    n = len(numbers)
    for i in range(n):
        for j in range(i + 1, n):
            if numbers[i] + numbers[j] == target:
                return [i + 1, j + 1]       # problem wants 1-based indices
    return []


# ---------------- Approach 2: Optimal (Two Pointers) ----------------
# Idea: put one pointer at each end. Sum too big -> move right pointer left.
#       Sum too small -> move left pointer right. (Works because it is sorted.)
# Time: O(n)   Space: O(1)
def two_sum_sorted_optimal(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        elif total < target:
            left += 1                       # need a bigger sum
        else:
            right -= 1                      # need a smaller sum
    return []


# ---------------- Test ----------------
if __name__ == "__main__":
    numbers, target = [2, 7, 11, 15], 9     # expected [1, 2]
    print("Brute  :", two_sum_sorted_brute(numbers, target))
    print("Optimal:", two_sum_sorted_optimal(numbers, target))

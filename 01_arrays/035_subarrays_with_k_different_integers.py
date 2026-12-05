"""
#35  Subarrays with K Different Integers   [Hard | Stretch]
Category : Arrays  ->  Sliding Window
Link     : https://leetcode.com/problems/subarrays-with-k-different-integers/
Problem  : Count subarrays that contain exactly k different integers.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/035_subarrays_with_k_different_integers.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every start index, extend right while tracking distinct values.
# Time: O(n^2)   Space: O(n)
def subarrays_with_k_distinct_brute(nums, k):
    count = 0
    for start in range(len(nums)):
        seen = set()
        for end in range(start, len(nums)):
            seen.add(nums[end])
            if len(seen) == k:
                count += 1
            elif len(seen) > k:             # too many distinct -> stop
                break
    return count


# ---------------- Approach 2: Optimal (atMost(k) - atMost(k-1)) ----------------
# Idea: "exactly k" is hard, but "at most k" is an easy sliding window.
#       exactly(k) = atMost(k) - atMost(k - 1).
# Time: O(n)   Space: O(n)
def subarrays_with_k_distinct_optimal(nums, k):
    def at_most(limit):
        count = {}
        left = 0
        total = 0
        for right in range(len(nums)):
            count[nums[right]] = count.get(nums[right], 0) + 1
            while len(count) > limit:       # too many distinct -> shrink
                count[nums[left]] -= 1
                if count[nums[left]] == 0:
                    del count[nums[left]]
                left += 1
            total += right - left + 1       # all subarrays ending at 'right' are valid
        return total

    return at_most(k) - at_most(k - 1)


# ---------------- Test ----------------
if __name__ == "__main__":
    nums, k = [1, 2, 1, 2, 3], 2            # expected 7
    print("Brute  :", subarrays_with_k_distinct_brute(nums, k))
    print("Optimal:", subarrays_with_k_distinct_optimal(nums, k))

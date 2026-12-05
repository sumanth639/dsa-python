"""
#19  Median of Two Sorted Arrays   [Hard | Stretch]
Category : Arrays  ->  Searching (Binary Search)
Link     : https://leetcode.com/problems/median-of-two-sorted-arrays/
Problem  : Return the median of two sorted arrays in O(log(m+n)) time.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/019_median_of_two_sorted_arrays.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: merge both arrays, sort, then pick the middle element(s).
# Time: O((m+n) log(m+n))   Space: O(m+n)
def find_median_brute(nums1, nums2):
    merged = sorted(nums1 + nums2)
    n = len(merged)
    if n % 2 == 1:
        return merged[n // 2]
    return (merged[n // 2 - 1] + merged[n // 2]) / 2


# ---------------- Approach 2: Optimal (Binary Search on partition) ----------------
# Idea: split both arrays into a LEFT group and a RIGHT group so that
#       (a) left group has half of all elements, (b) every left value <= every right value.
#       Binary search how many elements to take from the smaller array.
# Time: O(log(min(m, n)))   Space: O(1)
def find_median_optimal(nums1, nums2):
    if len(nums1) > len(nums2):             # always binary search the smaller array
        nums1, nums2 = nums2, nums1
    m, n = len(nums1), len(nums2)
    half = (m + n + 1) // 2                 # size of the left group
    low, high = 0, m

    while low <= high:
        i = (low + high) // 2               # elements taken from nums1
        j = half - i                        # elements taken from nums2
        # the 4 border values (use +-infinity when a side is empty)
        left1 = nums1[i - 1] if i > 0 else float("-inf")
        right1 = nums1[i] if i < m else float("inf")
        left2 = nums2[j - 1] if j > 0 else float("-inf")
        right2 = nums2[j] if j < n else float("inf")

        if left1 <= right2 and left2 <= right1:       # perfect partition
            if (m + n) % 2 == 1:
                return max(left1, left2)
            return (max(left1, left2) + min(right1, right2)) / 2
        elif left1 > right2:                # took too many from nums1
            high = i - 1
        else:                               # took too few from nums1
            low = i + 1
    return 0.0


# ---------------- Test ----------------
if __name__ == "__main__":
    print("Brute  :", find_median_brute([1, 3], [2]))          # expected 2
    print("Optimal:", find_median_optimal([1, 3], [2]))
    print("Brute  :", find_median_brute([1, 2], [3, 4]))       # expected 2.5
    print("Optimal:", find_median_optimal([1, 2], [3, 4]))

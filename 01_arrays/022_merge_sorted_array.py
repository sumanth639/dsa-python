"""
#22  Merge Sorted Array   [Easy | Must]
Category : Arrays  ->  Two Pointers
Link     : https://leetcode.com/problems/merge-sorted-array/
Problem  : Merge sorted nums2 into sorted nums1 in-place (nums1 has m real values then n empty slots).

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/022_merge_sorted_array.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: copy nums2 into the empty tail of nums1, then sort everything.
# Time: O((m+n) log(m+n))   Space: O(1)
def merge_brute(nums1, m, nums2, n):
    for i in range(n):
        nums1[m + i] = nums2[i]
    nums1.sort()
    return nums1


# ---------------- Approach 2: Optimal (Three Pointers from the back) ----------------
# Idea: fill nums1 from the END with the largest remaining value. Writing from
#       the back means we never overwrite a number we still need.
# Time: O(m+n)   Space: O(1)
def merge_optimal(nums1, m, nums2, n):
    i, j = m - 1, n - 1                     # last real element of each array
    write = m + n - 1                       # last slot of nums1
    while j >= 0:                           # when nums2 is used up we are done
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[write] = nums1[i]
            i -= 1
        else:
            nums1[write] = nums2[j]
            j -= 1
        write -= 1
    return nums1


# ---------------- Test ----------------
if __name__ == "__main__":
    nums1, m = [1, 2, 3, 0, 0, 0], 3        # expected [1, 2, 2, 3, 5, 6]
    nums2, n = [2, 5, 6], 3
    print("Brute  :", merge_brute(nums1[:], m, nums2, n))
    print("Optimal:", merge_optimal(nums1[:], m, nums2, n))

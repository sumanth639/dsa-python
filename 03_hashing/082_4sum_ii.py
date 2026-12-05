"""
#82  4Sum II   [Medium | Should]
Category : Hashing  ->  Design with HashMap / HashSet
Link     : https://leetcode.com/problems/4sum-ii/
Problem  : Count tuples (i, j, k, l) with nums1[i] + nums2[j] + nums3[k] + nums4[l] == 0.

How to run (open a terminal inside the "python" folder):
    python3 03_hashing/082_4sum_ii.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: four nested loops over every combination.
# Time: O(n^4)   Space: O(1)
def four_sum_count_brute(nums1, nums2, nums3, nums4):
    count = 0
    for a in nums1:
        for b in nums2:
            for c in nums3:
                for d in nums4:
                    if a + b + c + d == 0:
                        count += 1
    return count


# ---------------- Approach 2: Optimal (HashMap of pair sums) ----------------
# Idea: split into two halves. Store every sum a+b with its count. Then for every
#       c+d look up how many a+b equal -(c+d).
# Time: O(n^2)   Space: O(n^2)
def four_sum_count_optimal(nums1, nums2, nums3, nums4):
    sums = {}                               # (a + b) -> how many ways
    for a in nums1:
        for b in nums2:
            sums[a + b] = sums.get(a + b, 0) + 1
    count = 0
    for c in nums3:
        for d in nums4:
            count += sums.get(-(c + d), 0)
    return count


# ---------------- Test ----------------
if __name__ == "__main__":
    a, b, c, d = [1, 2], [-2, -1], [-1, 2], [0, 2]      # expected 2
    print("Brute  :", four_sum_count_brute(a, b, c, d))
    print("Optimal:", four_sum_count_optimal(a, b, c, d))

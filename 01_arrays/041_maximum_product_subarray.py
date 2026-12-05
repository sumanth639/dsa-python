"""
#41  Maximum Product Subarray   [Medium | Should]
Category : Arrays  ->  Prefix Sum / Kadane
Link     : https://leetcode.com/problems/maximum-product-subarray/
Problem  : Find the contiguous subarray with the largest PRODUCT and return that product.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/041_maximum_product_subarray.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: multiply every possible subarray and keep the max.
# Time: O(n^2)   Space: O(1)
def max_product_brute(nums):
    best = float("-inf")
    for start in range(len(nums)):
        product = 1
        for end in range(start, len(nums)):
            product *= nums[end]
            best = max(best, product)
    return best


# ---------------- Approach 2: Optimal (track max AND min product) ----------------
# Idea: a negative number flips big to small, so a very negative product can become
#       the biggest after another negative. Track both max and min ending here.
# Time: O(n)   Space: O(1)
def max_product_optimal(nums):
    cur_max = cur_min = best = nums[0]
    for num in nums[1:]:
        candidates = (num, cur_max * num, cur_min * num)
        cur_max = max(candidates)
        cur_min = min(candidates)
        best = max(best, cur_max)
    return best


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [2, 3, -2, 4]                    # expected 6
    print("Brute  :", max_product_brute(nums))
    print("Optimal:", max_product_optimal(nums))
    nums = [-2, 3, -4]                      # expected 24
    print("Brute  :", max_product_brute(nums))
    print("Optimal:", max_product_optimal(nums))

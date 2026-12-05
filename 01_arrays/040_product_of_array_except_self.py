"""
#40  Product of Array Except Self   [Medium | Must]
Category : Arrays  ->  Prefix Sum / Kadane
Link     : https://leetcode.com/problems/product-of-array-except-self/
Problem  : Return an array where answer[i] = product of all elements except nums[i] (no division).

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/040_product_of_array_except_self.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every index multiply all the other elements together.
# Time: O(n^2)   Space: O(1) extra
def product_except_self_brute(nums):
    n = len(nums)
    result = []
    for i in range(n):
        product = 1
        for j in range(n):
            if j != i:                      # skip itself
                product *= nums[j]
        result.append(product)
    return result


# ---------------- Approach 2: Optimal (Prefix * Suffix products) ----------------
# Idea: answer[i] = (product of everything LEFT of i) * (product of everything RIGHT of i).
#       First pass stores left products; second pass multiplies in right products.
# Time: O(n)   Space: O(1) extra (output not counted)
def product_except_self_optimal(nums):
    n = len(nums)
    result = [1] * n
    left = 1
    for i in range(n):                      # result[i] = product of nums[0..i-1]
        result[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):          # multiply by product of nums[i+1..end]
        result[i] *= right
        right *= nums[i]
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [1, 2, 3, 4]                     # expected [24, 12, 8, 6]
    print("Brute  :", product_except_self_brute(nums))
    print("Optimal:", product_except_self_optimal(nums))

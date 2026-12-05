"""
#4  Majority Element   [Easy | Must]
Category : Arrays  ->  Counting / Frequency (HashMap)
Link     : https://leetcode.com/problems/majority-element/
Problem  : Return the element that appears more than n/2 times (it always exists).

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/004_majority_element.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: count every element; return the one whose count is more than n/2.
# Time: O(n^2)   Space: O(1)
def majority_element_brute(nums):
    n = len(nums)
    for num in nums:
        if nums.count(num) > n // 2:
            return num
    return -1


# ---------------- Approach 2: Optimal (Boyer-Moore Voting) ----------------
# Idea: keep a candidate and a counter. Same number -> +1, different -> -1.
#       When the counter hits 0 pick a new candidate. The majority survives.
# Time: O(n)   Space: O(1)
def majority_element_optimal(nums):
    candidate = None
    count = 0
    for num in nums:
        if count == 0:                      # nobody is leading -> take this number
            candidate = num
        count += 1 if num == candidate else -1
    return candidate


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [2, 2, 1, 1, 1, 2, 2]            # expected 2
    print("Brute  :", majority_element_brute(nums))
    print("Optimal:", majority_element_optimal(nums))

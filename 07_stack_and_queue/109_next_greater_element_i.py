"""
#109  Next Greater Element I   [Easy | Must]
Category : Stack & Queue  ->  Monotonic Stack
Link     : https://leetcode.com/problems/next-greater-element-i/
Problem  : For each number in nums1 (a subset of nums2) find the next greater element to its right in nums2 (else -1).

How to run (open a terminal inside the "python" folder):
    python3 07_stack_and_queue/109_next_greater_element_i.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for each value in nums1 locate it in nums2, then scan to the right for something bigger.
# Time: O(n * m)   Space: O(1)
def next_greater_element_brute(nums1, nums2):
    result = []
    for value in nums1:
        position = nums2.index(value)       # where is it in nums2?
        answer = -1
        for j in range(position + 1, len(nums2)):
            if nums2[j] > value:
                answer = nums2[j]
                break
        result.append(answer)
    return result


# ---------------- Approach 2: Optimal (Monotonic Stack + HashMap) ----------------
# Idea: scan nums2 once with a stack of numbers waiting for a bigger one (decreasing order).
#       When a bigger number arrives, it is the answer for every smaller number on the stack.
# Time: O(n + m)   Space: O(m)
def next_greater_element_optimal(nums1, nums2):
    next_greater = {}                       # number -> its next greater element
    stack = []
    for num in nums2:
        while stack and stack[-1] < num:    # num is the answer for these waiting numbers
            next_greater[stack.pop()] = num
        stack.append(num)
    return [next_greater.get(value, -1) for value in nums1]


# ---------------- Test ----------------
if __name__ == "__main__":
    nums1, nums2 = [4, 1, 2], [1, 3, 4, 2]  # expected [-1, 3, -1]
    print("Brute  :", next_greater_element_brute(nums1, nums2))
    print("Optimal:", next_greater_element_optimal(nums1, nums2))

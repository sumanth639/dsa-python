"""
#20  Move Zeroes   [Easy | Must]
Category : Arrays  ->  Two Pointers
Link     : https://leetcode.com/problems/move-zeroes/
Problem  : Move all 0s to the end of the array in-place, keeping the order of the non-zero elements.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/020_move_zeroes.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: copy the non-zero numbers into a NEW list, pad with zeros, copy back.
# Time: O(n)   Space: O(n) extra list
def move_zeroes_brute(nums):
    non_zero = [x for x in nums if x != 0]
    zeros = [0] * (len(nums) - len(non_zero))
    nums[:] = non_zero + zeros              # write back into the original list
    return nums


# ---------------- Approach 2: Optimal (Two Pointers, in-place) ----------------
# Idea: 'write' marks where the next non-zero must go. Scan with 'read';
#       whenever nums[read] is non-zero, swap it into the 'write' slot.
# Time: O(n)   Space: O(1)
def move_zeroes_optimal(nums):
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1
    return nums


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [0, 1, 0, 3, 12]                 # expected [1, 3, 12, 0, 0]
    print("Brute  :", move_zeroes_brute(nums[:]))
    print("Optimal:", move_zeroes_optimal(nums[:]))

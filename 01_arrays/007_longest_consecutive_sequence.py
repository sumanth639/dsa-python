"""
#7  Longest Consecutive Sequence   [Medium | Must]
Category : Arrays  ->  Counting / Frequency (HashMap)
Link     : https://leetcode.com/problems/longest-consecutive-sequence/
Problem  : Return the length of the longest run of consecutive integers (order in array does not matter).

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/007_longest_consecutive_sequence.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every number, keep checking if number+1, number+2... exist in the list.
# Time: O(n^3) worst case (list lookup is O(n))   Space: O(1)
def longest_consecutive_brute(nums):
    best = 0
    for num in nums:
        current = num
        length = 1
        while (current + 1) in nums:        # 'in' on a list scans the whole list
            current += 1
            length += 1
        best = max(best, length)
    return best


# ---------------- Approach 2: Optimal (Set, start only at sequence starts) ----------------
# Idea: put everything in a set (O(1) lookup). Only start counting from a number
#       that has NO left neighbour (num-1 not in set) - that is the start of a run.
# Time: O(n)   Space: O(n)
def longest_consecutive_optimal(nums):
    num_set = set(nums)
    best = 0
    for num in num_set:
        if num - 1 not in num_set:          # num is the start of a sequence
            current = num
            length = 1
            while current + 1 in num_set:
                current += 1
                length += 1
            best = max(best, length)
    return best


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [100, 4, 200, 1, 3, 2]           # expected 4  (1,2,3,4)
    print("Brute  :", longest_consecutive_brute(nums))
    print("Optimal:", longest_consecutive_optimal(nums))

"""
#18  Split Array Largest Sum   [Hard | Stretch]
Category : Arrays  ->  Searching (Binary Search)
Link     : https://leetcode.com/problems/split-array-largest-sum/
Problem  : Split the array into k non-empty continuous parts so the largest part-sum is as small as possible.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/018_split_array_largest_sum.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: try EVERY way to cut the array into k parts (recursion) and keep the best.
# Time: exponential   Space: O(k) recursion
def split_array_brute(nums, k):
    n = len(nums)

    def solve(start, parts):
        if parts == 1:                      # last part takes everything that is left
            return sum(nums[start:])
        best = float("inf")
        # leave at least (parts-1) elements for the remaining parts
        for end in range(start, n - parts + 1):
            left = sum(nums[start:end + 1])
            right = solve(end + 1, parts - 1)
            best = min(best, max(left, right))
        return best

    return solve(0, k)


# ---------------- Approach 2: Optimal (Binary Search on the Answer) ----------------
# Idea: guess the largest allowed part-sum "limit". Greedily fill parts; if we need
#       <= k parts the limit is feasible. Binary search the smallest feasible limit.
# Time: O(n log(sum))   Space: O(1)
def split_array_optimal(nums, k):
    def parts_needed(limit):
        parts, current = 1, 0
        for x in nums:
            if current + x > limit:         # current part is full -> start a new one
                parts += 1
                current = 0
            current += x
        return parts

    low, high = max(nums), sum(nums)
    while low < high:
        mid = (low + high) // 2
        if parts_needed(mid) <= k:
            high = mid
        else:
            low = mid + 1
    return low


# ---------------- Test ----------------
if __name__ == "__main__":
    nums, k = [7, 2, 5, 10, 8], 2           # expected 18
    print("Brute  :", split_array_brute(nums, k))
    print("Optimal:", split_array_optimal(nums, k))

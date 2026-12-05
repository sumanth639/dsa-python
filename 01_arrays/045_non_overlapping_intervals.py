"""
#45  Non-overlapping Intervals   [Medium | Should]
Category : Arrays  ->  Sorting & Intervals
Link     : https://leetcode.com/problems/non-overlapping-intervals/
Problem  : Return the minimum number of intervals to remove so the rest do not overlap.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/045_non_overlapping_intervals.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every interval try both choices (KEEP it or SKIP it) with recursion,
#       and find the largest set we can keep. Answer = total - kept.
# Time: O(2^n)   Space: O(n) recursion
def erase_overlap_brute(intervals):
    intervals = sorted(intervals)

    def best_kept(index, last_end):
        if index == len(intervals):
            return 0
        start, end = intervals[index]
        skip = best_kept(index + 1, last_end)               # choice 1: skip it
        keep = 0
        if start >= last_end:                               # choice 2: keep it (if no overlap)
            keep = 1 + best_kept(index + 1, end)
        return max(skip, keep)

    return len(intervals) - best_kept(0, float("-inf"))


# ---------------- Approach 2: Optimal (Greedy: sort by END time) ----------------
# Idea: always keep the interval that ENDS earliest - it leaves the most room.
#       Any interval that starts before the last kept end overlaps -> remove it.
# Time: O(n log n)   Space: O(1)
def erase_overlap_optimal(intervals):
    intervals = sorted(intervals, key=lambda x: x[1])       # earliest end first
    removed = 0
    last_end = float("-inf")
    for start, end in intervals:
        if start >= last_end:               # no overlap -> keep it
            last_end = end
        else:                               # overlap -> remove this one
            removed += 1
    return removed


# ---------------- Test ----------------
if __name__ == "__main__":
    intervals = [[1, 2], [2, 3], [3, 4], [1, 3]]            # expected 1
    print("Brute  :", erase_overlap_brute(intervals))
    print("Optimal:", erase_overlap_optimal(intervals))

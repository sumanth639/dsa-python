"""
#44  Insert Interval   [Medium | Should]
Category : Arrays  ->  Sorting & Intervals
Link     : https://leetcode.com/problems/insert-interval/
Problem  : Insert a new interval into a sorted, non-overlapping list and merge if needed.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/044_insert_interval.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: append the new interval, sort everything, then run the normal "merge intervals".
# Time: O(n log n)   Space: O(n)
def insert_interval_brute(intervals, new_interval):
    all_intervals = sorted(intervals + [new_interval], key=lambda x: x[0])
    merged = [list(all_intervals[0])]
    for start, end in all_intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


# ---------------- Approach 2: Optimal (one pass, 3 phases) ----------------
# Idea: the list is already sorted, so no sorting needed:
#       1) copy intervals that end BEFORE the new one starts
#       2) merge all intervals that overlap the new one
#       3) copy the intervals that start AFTER the new one ends
# Time: O(n)   Space: O(n)
def insert_interval_optimal(intervals, new_interval):
    result = []
    i = 0
    n = len(intervals)
    while i < n and intervals[i][1] < new_interval[0]:      # phase 1
        result.append(intervals[i])
        i += 1
    while i < n and intervals[i][0] <= new_interval[1]:     # phase 2: overlapping
        new_interval = [min(new_interval[0], intervals[i][0]),
                        max(new_interval[1], intervals[i][1])]
        i += 1
    result.append(new_interval)
    while i < n:                                            # phase 3
        result.append(intervals[i])
        i += 1
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    intervals, new = [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]
    # expected [[1,2],[3,10],[12,16]]
    print("Brute  :", insert_interval_brute(intervals, new))
    print("Optimal:", insert_interval_optimal(intervals, new))

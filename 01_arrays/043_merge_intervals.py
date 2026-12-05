"""
#43  Merge Intervals   [Medium | Must]
Category : Arrays  ->  Sorting & Intervals
Link     : https://leetcode.com/problems/merge-intervals/
Problem  : Merge all overlapping intervals and return the non-overlapping result.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/043_merge_intervals.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: keep looking for ANY two overlapping intervals and merge them,
#       repeat until no pair overlaps anymore.
# Time: O(n^3) worst case   Space: O(n)
def merge_intervals_brute(intervals):
    intervals = [list(x) for x in intervals]
    merged_something = True
    while merged_something:
        merged_something = False
        for i in range(len(intervals)):
            for j in range(i + 1, len(intervals)):
                a, b = intervals[i], intervals[j]
                if a[0] <= b[1] and b[0] <= a[1]:           # they overlap
                    intervals[i] = [min(a[0], b[0]), max(a[1], b[1])]
                    intervals.pop(j)
                    merged_something = True
                    break
            if merged_something:
                break
    return sorted(intervals)


# ---------------- Approach 2: Optimal (Sort + Sweep) ----------------
# Idea: sort by start. Then one pass: if the next interval starts before the
#       last merged one ends, extend that one; otherwise start a new interval.
# Time: O(n log n)   Space: O(n)
def merge_intervals_optimal(intervals):
    intervals = sorted(intervals, key=lambda x: x[0])
    merged = [list(intervals[0])]
    for start, end in intervals[1:]:
        last = merged[-1]
        if start <= last[1]:                # overlap -> extend the last interval
            last[1] = max(last[1], end)
        else:                               # gap -> new interval
            merged.append([start, end])
    return merged


# ---------------- Test ----------------
if __name__ == "__main__":
    intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]     # expected [[1,6],[8,10],[15,18]]
    print("Brute  :", merge_intervals_brute(intervals))
    print("Optimal:", merge_intervals_optimal(intervals))

"""
#165  Find Median from Data Stream   [Hard | Stretch]
Category : Heap / Priority Queue  ->  Scheduling / Two Heaps
Link     : https://leetcode.com/problems/find-median-from-data-stream/
Problem  : Design MedianFinder: addNum(num) and findMedian() on a growing stream of numbers.

How to run (open a terminal inside the "python" folder):
    python3 10_heap_priority_queue/165_find_median_from_data_stream.py
"""

# ---------------- Approach 1: Brute Force (sort on every query) ----------------
# Idea: keep all numbers in a list; sort when asked for the median and pick the middle.
# Time: addNum O(1), findMedian O(n log n)   Space: O(n)
class MedianFinderBrute:
    def __init__(self):
        self.nums = []

    def add_num(self, num):
        self.nums.append(num)

    def find_median(self):
        ordered = sorted(self.nums)
        n = len(ordered)
        if n % 2 == 1:
            return ordered[n // 2]
        return (ordered[n // 2 - 1] + ordered[n // 2]) / 2


# ---------------- Approach 2: Optimal (two heaps) ----------------
# Idea: keep the SMALLER half in a max-heap ('low') and the LARGER half in a min-heap
#       ('high'), sizes balanced. The median is the top of 'low' or the average of both tops.
# Time: addNum O(log n), findMedian O(1)   Space: O(n)
import heapq


class MedianFinderOptimal:
    def __init__(self):
        self.low = []                       # max-heap (stored as negatives)
        self.high = []                      # min-heap

    def add_num(self, num):
        heapq.heappush(self.low, -num)                      # 1) put in the lower half
        heapq.heappush(self.high, -heapq.heappop(self.low)) # 2) move its biggest to the upper half
        if len(self.high) > len(self.low):                  # 3) keep low >= high in size
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def find_median(self):
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (-self.low[0] + self.high[0]) / 2


# ---------------- Test ----------------
if __name__ == "__main__":
    for name, mf in (("Brute  ", MedianFinderBrute()), ("Optimal", MedianFinderOptimal())):
        out = []
        for value in (1, 2):
            mf.add_num(value)
        out.append(mf.find_median())        # 1.5
        mf.add_num(3)
        out.append(mf.find_median())        # 2
        print(name + ":", out)              # expected [1.5, 2]

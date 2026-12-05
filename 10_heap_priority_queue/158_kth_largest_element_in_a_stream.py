"""
#158  Kth Largest Element in a Stream   [Easy | Must]
Category : Heap / Priority Queue  ->  Top-K Elements
Link     : https://leetcode.com/problems/kth-largest-element-in-a-stream/
Problem  : Design a class that keeps the kth largest element of a stream; add(val) returns it.

How to run (open a terminal inside the "python" folder):
    python3 10_heap_priority_queue/158_kth_largest_element_in_a_stream.py
"""

# ---------------- Approach 1: Brute Force (re-sort after every add) ----------------
# Idea: store all numbers in a list; after each add, sort it and read the kth from the end.
# Time: add() O(n log n)   Space: O(n)
class KthLargestBrute:
    def __init__(self, k, nums):
        self.k = k
        self.nums = list(nums)

    def add(self, val):
        self.nums.append(val)
        self.nums.sort()
        return self.nums[-self.k]           # kth largest


# ---------------- Approach 2: Optimal (Min-Heap of size k) ----------------
# Idea: keep only the k LARGEST numbers in a min-heap. The smallest of those (the heap's
#       top) is exactly the kth largest overall.
# Time: add() O(log k)   Space: O(k)
import heapq


class KthLargestOptimal:
    def __init__(self, k, nums):
        self.k = k
        self.heap = []
        for num in nums:
            self.add(num)

    def add(self, val):
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:         # too many -> drop the smallest
            heapq.heappop(self.heap)
        return self.heap[0]


# ---------------- Test ----------------
if __name__ == "__main__":
    for name, obj in (("Brute  ", KthLargestBrute(3, [4, 5, 8, 2])), ("Optimal", KthLargestOptimal(3, [4, 5, 8, 2]))):
        print(name + ":", [obj.add(v) for v in (3, 5, 10, 9, 4)])     # expected [4, 5, 5, 8, 8]

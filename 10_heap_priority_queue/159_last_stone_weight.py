"""
#159  Last Stone Weight   [Easy | Must]
Category : Heap / Priority Queue  ->  Top-K Elements
Link     : https://leetcode.com/problems/last-stone-weight/
Problem  : Repeatedly smash the two heaviest stones; return the weight of the last stone (or 0).

How to run (open a terminal inside the "python" folder):
    python3 10_heap_priority_queue/159_last_stone_weight.py
"""

# ---------------- Approach 1: Brute Force (sort every round) ----------------
# Idea: each round sort the list, take the two largest, smash them, put back the leftover.
# Time: O(n^2 log n)   Space: O(1)
def last_stone_weight_brute(stones):
    stones = stones[:]
    while len(stones) > 1:
        stones.sort()
        first = stones.pop()                # heaviest
        second = stones.pop()               # second heaviest
        if first != second:
            stones.append(first - second)
    return stones[0] if stones else 0


# ---------------- Approach 2: Optimal (Max-Heap) ----------------
# Idea: a heap gives the largest stone in O(log n). Python's heapq is a MIN-heap, so
#       store NEGATIVE weights to make the largest stone come out first.
# Time: O(n log n)   Space: O(n)
import heapq


def last_stone_weight_optimal(stones):
    heap = [-s for s in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        first = -heapq.heappop(heap)        # heaviest
        second = -heapq.heappop(heap)       # next heaviest
        if first != second:
            heapq.heappush(heap, -(first - second))
    return -heap[0] if heap else 0


# ---------------- Test ----------------
if __name__ == "__main__":
    for stones in ([2, 7, 4, 1, 8, 1], [1]):     # expected 1, 1
        print("Brute  :", last_stone_weight_brute(stones))
        print("Optimal:", last_stone_weight_optimal(stones))

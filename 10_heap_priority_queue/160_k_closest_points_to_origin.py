"""
#160  K Closest Points to Origin   [Medium | Must]
Category : Heap / Priority Queue  ->  Top-K Elements
Link     : https://leetcode.com/problems/k-closest-points-to-origin/
Problem  : Return the k points closest to the origin (0, 0).

How to run (open a terminal inside the "python" folder):
    python3 10_heap_priority_queue/160_k_closest_points_to_origin.py
"""

# ---------------- Approach 1: Brute Force (sort all points by distance) ----------------
# Idea: compute x*x + y*y for every point (no square root needed for comparing),
#       sort by it and take the first k.
# Time: O(n log n)   Space: O(n)
def k_closest_brute(points, k):
    ordered = sorted(points, key=lambda p: p[0] * p[0] + p[1] * p[1])
    return ordered[:k]


# ---------------- Approach 2: Optimal (Max-Heap of size k) ----------------
# Idea: keep the k closest points seen so far in a max-heap (farthest of them on top).
#       A new point that is closer than the top replaces it.
# Time: O(n log k)   Space: O(k)
import heapq


def k_closest_optimal(points, k):
    heap = []                               # stores (-distance, x, y): negative = max-heap
    for x, y in points:
        dist = x * x + y * y
        heapq.heappush(heap, (-dist, x, y))
        if len(heap) > k:
            heapq.heappop(heap)             # remove the farthest
    return [[x, y] for _, x, y in heap]


# ---------------- Test ----------------
if __name__ == "__main__":
    points, k = [[3, 3], [5, -1], [-2, 4]], 2       # expected [[-2,4], [3,3]]
    print("Brute  :", sorted(k_closest_brute(points, k)))
    print("Optimal:", sorted(k_closest_optimal(points, k)))

"""
#164  Reorganize String   [Medium | Should]
Category : Heap / Priority Queue  ->  Scheduling / Two Heaps
Link     : https://leetcode.com/problems/reorganize-string/
Problem  : Rearrange a string so no two adjacent characters are the same. Return "" if impossible.

How to run (open a terminal inside the "python" folder):
    python3 10_heap_priority_queue/164_reorganize_string.py
"""

# ---------------- Approach 1: Brute Force (try every permutation) ----------------
# Idea: generate all rearrangements and return the first one with no equal neighbours.
# Time: O(n! * n)   Space: O(n)
from itertools import permutations


def reorganize_string_brute(s):
    for arrangement in permutations(s):
        if all(arrangement[i] != arrangement[i + 1] for i in range(len(arrangement) - 1)):
            return "".join(arrangement)
    return ""


# ---------------- Approach 2: Optimal (Max-Heap, always place the most frequent letter) ----------------
# Idea: repeatedly take the two most frequent letters and write one of each (so they
#       cannot be equal neighbours), then put them back with their counts reduced.
# Time: O(n log 26)   Space: O(26)
import heapq


def reorganize_string_optimal(s):
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1
    heap = [(-c, ch) for ch, c in count.items()]    # max-heap by count (negative counts)
    heapq.heapify(heap)
    result = []
    while len(heap) >= 2:
        c1, ch1 = heapq.heappop(heap)       # most frequent
        c2, ch2 = heapq.heappop(heap)       # second most frequent
        result.append(ch1)
        result.append(ch2)
        if c1 + 1 < 0:                      # still has copies left (counts are negative)
            heapq.heappush(heap, (c1 + 1, ch1))
        if c2 + 1 < 0:
            heapq.heappush(heap, (c2 + 1, ch2))
    if heap:                                # one letter left over
        c, ch = heap[0]
        if c < -1:                          # it needs 2+ more spots -> impossible
            return ""
        result.append(ch)
    return "".join(result)


# ---------------- Test ----------------
def is_valid(result, original):
    """Different valid answers exist, so check the properties instead of the exact text."""
    if result == "":
        return "impossible"
    same_letters = sorted(result) == sorted(original)
    no_neighbours = all(result[i] != result[i + 1] for i in range(len(result) - 1))
    return same_letters and no_neighbours


if __name__ == "__main__":
    for s in ("aab", "aaab"):               # expected True, impossible
        print("Brute  :", is_valid(reorganize_string_brute(s), s))
        print("Optimal:", is_valid(reorganize_string_optimal(s), s))

"""
#161  Top K Frequent Words   [Medium | Should]
Category : Heap / Priority Queue  ->  Top-K Elements
Link     : https://leetcode.com/problems/top-k-frequent-words/
Problem  : Return the k most frequent words, sorted by frequency (ties broken alphabetically).

How to run (open a terminal inside the "python" folder):
    python3 10_heap_priority_queue/161_top_k_frequent_words.py
"""

# ---------------- Approach 1: Brute Force (sort every distinct word) ----------------
# Idea: count the words, sort ALL distinct words by (-count, word), take the first k.
# Time: O(n log n)   Space: O(n)
def top_k_frequent_words_brute(words, k):
    count = {}
    for word in words:
        count[word] = count.get(word, 0) + 1
    ordered = sorted(count.keys(), key=lambda w: (-count[w], w))
    return ordered[:k]


# ---------------- Approach 2: Optimal (Heap) ----------------
# Idea: put (-count, word) pairs in a min-heap: the most frequent word (and, on a tie,
#       the alphabetically smaller one) comes out first. Pop k times.
# Time: O(n + k log n)   Space: O(n)
import heapq


def top_k_frequent_words_optimal(words, k):
    count = {}
    for word in words:
        count[word] = count.get(word, 0) + 1
    heap = [(-c, word) for word, c in count.items()]
    heapq.heapify(heap)                     # O(n)
    return [heapq.heappop(heap)[1] for _ in range(k)]


# ---------------- Test ----------------
if __name__ == "__main__":
    words = ["i", "love", "leetcode", "i", "love", "coding"]
    print("Brute  :", top_k_frequent_words_brute(words, 2))       # expected ['i', 'love']
    print("Optimal:", top_k_frequent_words_optimal(words, 2))

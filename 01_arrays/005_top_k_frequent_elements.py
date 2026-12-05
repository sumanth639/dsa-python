"""
#5  Top K Frequent Elements   [Medium | Must]
Category : Arrays  ->  Counting / Frequency (HashMap)
Link     : https://leetcode.com/problems/top-k-frequent-elements/
Problem  : Return the k most frequent elements of the array (any order).

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/005_top_k_frequent_elements.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: count frequencies, then SORT all (number, count) pairs by count.
# Time: O(n log n)   Space: O(n)
def top_k_frequent_brute(nums, k):
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1
    # sort numbers by their count, biggest first
    ordered = sorted(freq.keys(), key=lambda x: freq[x], reverse=True)
    return ordered[:k]


# ---------------- Approach 2: Optimal (Bucket Sort) ----------------
# Idea: a number can appear at most n times. Make buckets where
#       bucket[c] holds every number that appears exactly c times.
#       Then read buckets from the highest count down.
# Time: O(n)   Space: O(n)
def top_k_frequent_optimal(nums, k):
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1

    buckets = [[] for _ in range(len(nums) + 1)]   # index = frequency
    for num, count in freq.items():
        buckets[count].append(num)

    result = []
    for count in range(len(buckets) - 1, 0, -1):   # highest frequency first
        for num in buckets[count]:
            result.append(num)
            if len(result) == k:
                return result
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    nums, k = [1, 1, 1, 2, 2, 3], 2         # expected [1, 2]
    print("Brute  :", sorted(top_k_frequent_brute(nums, k)))
    print("Optimal:", sorted(top_k_frequent_optimal(nums, k)))

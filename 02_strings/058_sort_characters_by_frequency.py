"""
#58  Sort Characters By Frequency   [Medium | Should]
Category : Strings  ->  Counting / Frequency
Link     : https://leetcode.com/problems/sort-characters-by-frequency/
Problem  : Sort the characters of a string by frequency (most frequent first).

How to run (open a terminal inside the "python" folder):
    python3 02_strings/058_sort_characters_by_frequency.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: count each letter, then repeatedly pick the letter with the biggest count.
# Time: O(k^2 + n) where k = distinct letters   Space: O(n)
def frequency_sort_brute(s):
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1
    result = ""
    while count:
        best = max(count, key=lambda ch: count[ch])     # letter with the highest count
        result += best * count[best]
        del count[best]
    return result


# ---------------- Approach 2: Optimal (Bucket Sort by frequency) ----------------
# Idea: bucket[c] holds the letters that appear exactly c times. Read buckets
#       from the largest count to the smallest.
# Time: O(n)   Space: O(n)
def frequency_sort_optimal(s):
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1
    buckets = [[] for _ in range(len(s) + 1)]
    for ch, c in count.items():
        buckets[c].append(ch)
    result = []
    for c in range(len(s), 0, -1):          # high frequency first
        for ch in buckets[c]:
            result.append(ch * c)
    return "".join(result)


# ---------------- Test ----------------
if __name__ == "__main__":
    s = "aaabbc"                            # expected "aaabbc"
    print("Brute  :", frequency_sort_brute(s))
    print("Optimal:", frequency_sort_optimal(s))

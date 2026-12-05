"""
#221  Partition Labels   [Medium | Must]
Category : Greedy  ->  Greedy Choice / Scheduling
Link     : https://leetcode.com/problems/partition-labels/
Problem  : Partition a string into as many parts as possible so each letter appears in at most one part. Return the part sizes.

How to run (open a terminal inside the "python" folder):
    python3 13_greedy/221_partition_labels.py
"""

# ---------------- Approach 1: Brute Force (search the string for each letter's last position) ----------------
# Idea: a part must extend to the LAST occurrence of every letter inside it. Start a part at
#       'start', and keep extending its end by scanning the string from the back for each letter.
# Time: O(n^2)   Space: O(1)
def partition_labels_brute(s):
    n = len(s)
    result = []
    start = 0
    while start < n:
        end = start
        i = start
        while i <= end:
            for j in range(n - 1, end, -1):     # look for a later copy of s[i]
                if s[j] == s[i]:
                    end = j                     # the part must stretch at least to j
                    break
            i += 1
        result.append(end - start + 1)
        start = end + 1
    return result


# ---------------- Approach 2: Optimal (record last positions, then one pass) ----------------
# Idea: first note the last index of every letter. Then sweep: keep extending the current
#       part's end to the last index of each letter seen; when the sweep reaches that end, cut.
# Time: O(n)   Space: O(1) (26 letters)
def partition_labels_optimal(s):
    last = {ch: i for i, ch in enumerate(s)}    # last occurrence of each letter
    result = []
    start = end = 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:                        # everything in this part ends here
            result.append(end - start + 1)
            start = i + 1
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    for s in ("ababcbacadefegdehijhklij", "eccbbbbdec"):    # expected [9,7,8], [10]
        print("Brute  :", partition_labels_brute(s))
        print("Optimal:", partition_labels_optimal(s))

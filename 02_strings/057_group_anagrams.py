"""
#57  Group Anagrams   [Medium | Must]
Category : Strings  ->  Counting / Frequency
Link     : https://leetcode.com/problems/group-anagrams/
Problem  : Group the strings that are anagrams of each other.

How to run (open a terminal inside the "python" folder):
    python3 02_strings/057_group_anagrams.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for each word, compare it (sorted letters) with the first word of every
#       existing group. Join a matching group or start a new one.
# Time: O(n^2 * k log k)   Space: O(n*k)
def group_anagrams_brute(strs):
    groups = []
    for word in strs:
        placed = False
        for group in groups:
            if sorted(group[0]) == sorted(word):    # anagram of this group's first word
                group.append(word)
                placed = True
                break
        if not placed:
            groups.append([word])
    return groups


# ---------------- Approach 2: Optimal (HashMap with a letter-count key) ----------------
# Idea: anagrams share the same letter counts. Use the 26 counts as a dictionary key.
# Time: O(n * k)   Space: O(n*k)
def group_anagrams_optimal(strs):
    groups = {}                             # key -> list of words
    for word in strs:
        counts = [0] * 26
        for ch in word:
            counts[ord(ch) - ord("a")] += 1
        key = tuple(counts)                 # lists cannot be keys, tuples can
        groups.setdefault(key, []).append(word)
    return list(groups.values())


# ---------------- Test ----------------
if __name__ == "__main__":
    strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    # expected [["bat"], ["nat","tan"], ["ate","eat","tea"]] (any order)
    print("Brute  :", sorted(sorted(g) for g in group_anagrams_brute(strs)))
    print("Optimal:", sorted(sorted(g) for g in group_anagrams_optimal(strs)))

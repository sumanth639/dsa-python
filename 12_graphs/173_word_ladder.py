"""
#173  Word Ladder   [Hard | Stretch]
Category : Graphs  ->  BFS / DFS on Grid
Link     : https://leetcode.com/problems/word-ladder/
Problem  : Find the length of the shortest word-ladder from beginWord to endWord (change one letter at a time, every step must be in wordList).

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/173_word_ladder.py
"""

# ---------------- Approach 1: Brute Force (BFS comparing against the whole word list) ----------------
# Idea: BFS over words. To find the neighbours of a word, compare it with EVERY word in
#       the list and keep those that differ in exactly one letter.
# Time: O(N^2 * L)   Space: O(N)
def ladder_length_brute(begin_word, end_word, word_list):
    def one_apart(a, b):
        return sum(1 for x, y in zip(a, b) if x != y) == 1

    words = set(word_list)
    if end_word not in words:
        return 0
    queue = [(begin_word, 1)]
    visited = {begin_word}
    while queue:
        word, steps = queue.pop(0)
        if word == end_word:
            return steps
        for other in words:                 # scan the entire list for neighbours
            if other not in visited and one_apart(word, other):
                visited.add(other)
                queue.append((other, steps + 1))
    return 0


# ---------------- Approach 2: Optimal (BFS with wildcard buckets) ----------------
# Idea: "hot" and "hit" both match the pattern "h*t". Pre-group the words by pattern
#       (replace each position with '*'). Neighbours of a word = words sharing any pattern.
# Time: O(N * L^2)   Space: O(N * L)
def ladder_length_optimal(begin_word, end_word, word_list):
    words = set(word_list)
    if end_word not in words:
        return 0
    buckets = {}                            # pattern -> words matching it
    for word in words | {begin_word}:
        for i in range(len(word)):
            pattern = word[:i] + "*" + word[i + 1:]
            buckets.setdefault(pattern, []).append(word)

    queue = [(begin_word, 1)]
    visited = {begin_word}
    while queue:
        word, steps = queue.pop(0)
        if word == end_word:
            return steps
        for i in range(len(word)):
            pattern = word[:i] + "*" + word[i + 1:]
            for neighbour in buckets.get(pattern, []):
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append((neighbour, steps + 1))
    return 0


# ---------------- Test ----------------
if __name__ == "__main__":
    words = ["hot", "dot", "dog", "lot", "log", "cog"]
    print("Brute  :", ladder_length_brute("hit", "cog", words))                    # expected 5
    print("Optimal:", ladder_length_optimal("hit", "cog", words))
    print("Brute  :", ladder_length_brute("hit", "cog", ["hot", "dot", "dog", "lot", "log"]))   # expected 0
    print("Optimal:", ladder_length_optimal("hit", "cog", ["hot", "dot", "dog", "lot", "log"]))

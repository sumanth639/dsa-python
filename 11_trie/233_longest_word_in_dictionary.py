"""
#233  Longest Word in Dictionary   [Medium | Should]
Category : Trie  ->  Prefix Trees
Link     : https://leetcode.com/problems/longest-word-in-dictionary/
Problem  : Return the longest word that can be built one letter at a time from other words in the list (ties -> alphabetically smallest).

How to run (open a terminal inside the "python" folder):
    python3 11_trie/233_longest_word_in_dictionary.py
"""

# ---------------- Approach 1: Brute Force (check every prefix of every word) ----------------
# Idea: a word is "buildable" if EVERY one of its prefixes is also a word in the list.
#       Check each word, keep the longest (smallest alphabetically on ties).
# Time: O(n * L^2)   Space: O(n * L)
def longest_word_brute(words):
    word_set = set(words)
    best = ""
    for word in words:
        buildable = all(word[:i] in word_set for i in range(1, len(word)))
        if buildable:
            if len(word) > len(best) or (len(word) == len(best) and word < best):
                best = word
    return best


# ---------------- Approach 2: Optimal (Trie + DFS through word-ending nodes only) ----------------
# Idea: insert all words into a Trie. DFS from the root, but only step into a child if a
#       word ENDS there - that guarantees every prefix is a word. Visit children in
#       alphabetical order so the first longest word found is the smallest.
# Time: O(total letters)   Space: O(total letters)
class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None                    # the full word if one ends here


def longest_word_optimal(words):
    root = TrieNode()
    for word in words:
        node = root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.word = word

    best = ""

    def dfs(node):
        nonlocal best
        if node.word is not None and len(node.word) > len(best):
            best = node.word                # strictly longer only -> keeps the alphabetically first
        for ch in sorted(node.children):    # alphabetical order
            child = node.children[ch]
            if child.word is not None:      # only walk through complete words
                dfs(child)

    dfs(root)
    return best


# ---------------- Test ----------------
if __name__ == "__main__":
    for words in (["w", "wo", "wor", "worl", "world"], ["a", "banana", "app", "appl", "ap", "apply", "apple"]):   # expected world, apple
        print("Brute  :", longest_word_brute(words))
        print("Optimal:", longest_word_optimal(words))

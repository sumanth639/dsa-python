"""
#234  Design Add and Search Words Data Structure   [Medium | Should]
Category : Trie  ->  Prefix Trees
Link     : https://leetcode.com/problems/design-add-and-search-words-data-structure/
Problem  : Design a dictionary: addWord(word) and search(pattern) where '.' in the pattern matches any one letter.

How to run (open a terminal inside the "python" folder):
    python3 11_trie/234_design_add_and_search_words_data_structure.py
"""

# ---------------- Approach 1: Brute Force (list of words, compare letter by letter) ----------------
# Idea: keep all words in a list. To search, compare the pattern against every word of the
#       same length, treating '.' as a wildcard.
# Time: addWord O(1), search O(n * L)   Space: O(n * L)
class WordDictionaryBrute:
    def __init__(self):
        self.words = []

    def add_word(self, word):
        self.words.append(word)

    def search(self, pattern):
        for word in self.words:
            if len(word) != len(pattern):
                continue
            if all(p == "." or p == w for p, w in zip(pattern, word)):
                return True
        return False


# ---------------- Approach 2: Optimal (Trie + DFS on '.') ----------------
# Idea: store words in a Trie. For a normal letter follow that one child; for '.' try
#       EVERY child (DFS). Words that do not share a prefix are never compared.
# Time: addWord O(L), search O(L) typically (26^L worst case with many dots)   Space: O(total letters)
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False


class WordDictionaryOptimal:
    def __init__(self):
        self.root = TrieNode()

    def add_word(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_word = True

    def search(self, pattern):
        def dfs(node, i):
            if i == len(pattern):
                return node.is_word
            ch = pattern[i]
            if ch == ".":                   # wildcard: try every child
                return any(dfs(child, i + 1) for child in node.children.values())
            if ch not in node.children:
                return False
            return dfs(node.children[ch], i + 1)

        return dfs(self.root, 0)


# ---------------- Test ----------------
if __name__ == "__main__":
    for name, wd in (("Brute  ", WordDictionaryBrute()), ("Optimal", WordDictionaryOptimal())):
        for word in ("bad", "dad", "mad"):
            wd.add_word(word)
        print(name + ":", [wd.search("pad"), wd.search("bad"), wd.search(".ad"), wd.search("b..")])
        # expected [False, True, True, True]

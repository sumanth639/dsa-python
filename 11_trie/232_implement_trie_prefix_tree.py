"""
#232  Implement Trie (Prefix Tree)   [Medium | Must]
Category : Trie  ->  Prefix Trees
Link     : https://leetcode.com/problems/implement-trie-prefix-tree/
Problem  : Implement a Trie (prefix tree) with insert(word), search(word) and startsWith(prefix).

How to run (open a terminal inside the "python" folder):
    python3 11_trie/232_implement_trie_prefix_tree.py
"""

# ---------------- Approach 1: Brute Force (a plain list of words) ----------------
# Idea: store every word in a list. search compares with each word; startsWith checks each
#       word's beginning.
# Time: insert O(1), search O(n * L), startsWith O(n * L)   Space: O(n * L)
class TrieBrute:
    def __init__(self):
        self.words = []

    def insert(self, word):
        self.words.append(word)

    def search(self, word):
        return word in self.words

    def starts_with(self, prefix):
        for word in self.words:
            if word.startswith(prefix):
                return True
        return False


# ---------------- Approach 2: Optimal (a real Trie: tree of letters) ----------------
# Idea: every node has a dictionary letter -> child node. A word is a path from the root;
#       a flag marks where a complete word ends. Search/prefix only walk len(word) nodes.
# Time: O(L) per operation   Space: O(total letters)
class TrieNode:
    def __init__(self):
        self.children = {}                  # letter -> TrieNode
        self.is_word = False                # does a word end at this node?


class TrieOptimal:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()      # create the path as we go
            node = node.children[ch]
        node.is_word = True

    def _walk(self, text):
        """Follow 'text' from the root; return the last node or None if the path breaks."""
        node = self.root
        for ch in text:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and node.is_word

    def starts_with(self, prefix):
        return self._walk(prefix) is not None


# ---------------- Test ----------------
if __name__ == "__main__":
    for name, trie in (("Brute  ", TrieBrute()), ("Optimal", TrieOptimal())):
        trie.insert("apple")
        out = [trie.search("apple"), trie.search("app"), trie.starts_with("app")]
        trie.insert("app")
        out.append(trie.search("app"))
        print(name + ":", out)              # expected [True, False, True, True]

"""
#235  Word Search II   [Hard | Stretch]
Category : Trie  ->  Prefix Trees
Link     : https://leetcode.com/problems/word-search-ii/
Problem  : Find all words from a list that can be formed on a letter board by moving to adjacent cells (no cell reused in a word).

How to run (open a terminal inside the "python" folder):
    python3 11_trie/235_word_search_ii.py
"""

# ---------------- Approach 1: Brute Force (run Word Search for every word separately) ----------------
# Idea: for each word, DFS from every cell exactly like "Word Search I".
# Time: O(W * m * n * 4^L)   Space: O(L)
def find_words_brute(board, words):
    rows, cols = len(board), len(board[0])

    def exists(word):
        def dfs(r, c, index):
            if index == len(word):
                return True
            if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[index]:
                return False
            saved = board[r][c]
            board[r][c] = "#"               # mark as used
            found = (dfs(r + 1, c, index + 1) or dfs(r - 1, c, index + 1) or
                     dfs(r, c + 1, index + 1) or dfs(r, c - 1, index + 1))
            board[r][c] = saved             # restore
            return found

        return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))

    return [word for word in words if exists(word)]


# ---------------- Approach 2: Optimal (Trie of all words + one DFS over the board) ----------------
# Idea: put all words in a Trie, then DFS from every cell following the Trie. A path that
#       is not a prefix of any word is abandoned immediately, and ALL words are searched at once.
# Time: O(m * n * 4^L) worst case, but heavily pruned   Space: O(total letters)
class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None                    # full word if one ends here


def find_words_optimal(board, words):
    root = TrieNode()
    for word in words:
        node = root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.word = word

    rows, cols = len(board), len(board[0])
    found = []

    def dfs(r, c, parent):
        ch = board[r][c]
        node = parent.children.get(ch)
        if node is None:                    # no word continues this way
            return
        if node.word is not None:
            found.append(node.word)
            node.word = None                # avoid reporting the same word twice
        board[r][c] = "#"                   # mark as used
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                dfs(nr, nc, node)
        board[r][c] = ch                    # restore

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, root)
    return found


# ---------------- Test ----------------
if __name__ == "__main__":
    board = [list("oaan"), list("etae"), list("ihkr"), list("iflv")]
    words = ["oath", "pea", "eat", "rain"]                  # expected ['eat', 'oath']
    print("Brute  :", sorted(find_words_brute([row[:] for row in board], words)))
    print("Optimal:", sorted(find_words_optimal([row[:] for row in board], words)))

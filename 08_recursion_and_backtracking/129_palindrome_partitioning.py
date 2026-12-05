"""
#129  Palindrome Partitioning   [Medium | Should]
Category : Recursion & Backtracking  ->  Grid / Constraint Search
Link     : https://leetcode.com/problems/palindrome-partitioning/
Problem  : Split a string into pieces so that EVERY piece is a palindrome. Return all possible splits.

How to run (open a terminal inside the "python" folder):
    python3 08_recursion_and_backtracking/129_palindrome_partitioning.py
"""

# ---------------- Approach 1: Brute Force (try every way to cut) ----------------
# Idea: between n characters there are n-1 gaps; each gap is either "cut" or "no cut"
#       (2^(n-1) ways). For every way, check each piece with a palindrome test.
# Time: O(n * 2^n)   Space: O(n)
def partition_brute(s):
    n = len(s)
    result = []
    for mask in range(1 << (n - 1)):
        pieces = []
        start = 0
        for gap in range(n - 1):
            if (mask >> gap) & 1:           # cut after position 'gap'
                pieces.append(s[start:gap + 1])
                start = gap + 1
        pieces.append(s[start:])
        if all(piece == piece[::-1] for piece in pieces):
            result.append(pieces)
    return result


# ---------------- Approach 2: Optimal (Backtracking + precomputed palindrome table) ----------------
# Idea: first fill a table is_pal[i][j] = "is s[i..j] a palindrome?" (O(n^2)).
#       Then backtrack: pick the next piece only if the table says it is a palindrome.
# Time: O(n * 2^n) worst case, but no repeated palindrome checks   Space: O(n^2)
def partition_optimal(s):
    n = len(s)
    is_pal = [[False] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        for j in range(i, n):
            if s[i] == s[j] and (j - i < 2 or is_pal[i + 1][j - 1]):
                is_pal[i][j] = True

    result = []
    path = []

    def backtrack(start):
        if start == n:
            result.append(path[:])
            return
        for end in range(start, n):
            if is_pal[start][end]:          # piece s[start..end] is a palindrome
                path.append(s[start:end + 1])
                backtrack(end + 1)
                path.pop()

    backtrack(0)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    s = "aab"                               # expected [["a","a","b"], ["aa","b"]]
    print("Brute  :", sorted(partition_brute(s)))
    print("Optimal:", sorted(partition_optimal(s)))
